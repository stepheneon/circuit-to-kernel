"""Regression tests for port conflicts, failure cleanup, and bounded execution."""
from __future__ import annotations

import os
from pathlib import Path
import re
import signal
import socket
import subprocess
import sys
import unittest

from networking_integration import (
    CLIENT_TIMEOUT, EXIT_TIMEOUT, STARTUP_TIMEOUT, bounded_first_line,
)

ROOT = Path(__file__).resolve().parents[1]
TEST = [sys.executable, 'tests/networking_integration.py']
# Two TCP/UDP services (readiness, client, exit, worst-case terminate+kill),
# one HTTP service (client, shutdown), two final clients, plus scheduling slack.
# An arbitrary 25-second global limit was shorter than valid phase-local budgets.
INTEGRATION_TIMEOUT = (2 * (STARTUP_TIMEOUT + CLIENT_TIMEOUT + EXIT_TIMEOUT + 4)
                       + CLIENT_TIMEOUT + 2 + 2 * CLIENT_TIMEOUT + 5)


def run_isolated_harness(command: list[str], env: dict[str, str], *, timeout: float
                         ) -> subprocess.CompletedProcess[str]:
    """Bound total runtime and kill the entire Linux process group on timeout.

    subprocess.run(timeout=...) kills only the direct Python harness; its TCP/UDP
    grandchildren can otherwise keep listening after the test is interrupted.
    """
    proc = subprocess.Popen(command, cwd=ROOT, env=env, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            start_new_session=True)
    try:
        stdout, stderr = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired as exc:
        # The child is the leader of its own session, not the pytest session.
        # This terminates TCP/UDP server descendants as well as the harness.
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        stdout, stderr = proc.communicate(timeout=5)
        # TimeoutExpired may own bytes already drained from the pipes.
        # Preserve them in the diagnostic instead of silently dropping them.
        if exc.stdout:
            captured = exc.stdout.decode(errors='replace') if isinstance(exc.stdout, bytes) else exc.stdout
            stdout = stdout if stdout.startswith(captured) else captured + stdout
        if exc.stderr:
            captured = exc.stderr.decode(errors='replace') if isinstance(exc.stderr, bytes) else exc.stderr
            stderr = stderr if stderr.startswith(captured) else captured + stderr
        raise TimeoutError(
            f'network harness exceeded {timeout:.1f}s; killed process group '
            f'{proc.pid}; stdout tail={stdout[-2000:]!r}; '
            f'stderr tail={stderr[-2000:]!r}'
        ) from exc
    return subprocess.CompletedProcess(command, proc.returncode, stdout, stderr)


class NetworkHarnessReliability(unittest.TestCase):

    def execute(self, *, extra_env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
        env = os.environ.copy()
        env.pop('P0_TEST_INJECT_FAILURE', None)
        if extra_env:
            env.update(extra_env)
        result = run_isolated_harness(TEST, env, timeout=INTEGRATION_TIMEOUT)
        return result

    def test_normal_integration(self):
        result = self.execute()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('networking integration checks PASS', result.stdout)
        self.assertRegex(result.stdout, r'TIMING integration total_s=\d+\.\d+')

    def test_legacy_ports_occupied_do_not_block_dynamic_tests(self):
        sockets = []
        try:
            for protocol, port in [(socket.SOCK_STREAM, 65432),
                                   (socket.SOCK_DGRAM, 39002),
                                   (socket.SOCK_STREAM, 39003)]:
                sock = socket.socket(socket.AF_INET, protocol)
                try:
                    sock.bind(('127.0.0.1', port))
                except OSError as exc:
                    sock.close()
                    self.skipTest(f'cannot reserve legacy port {port}: {exc}')
                if protocol == socket.SOCK_STREAM:
                    sock.listen(1)
                sockets.append(sock)
            result = self.execute()
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn('TCP echo PASS', result.stdout)
            self.assertIn('UDP echo PASS', result.stdout)
            self.assertIn('HTTP lab PASS', result.stdout)
        finally:
            for sock in sockets:
                sock.close()

    def test_forced_harness_timeout_releases_descendant_socket(self):
        # A controlled local process tree reproduces the pre-fix orphan bug.
        # Its grandchild binds a loopback socket, prints the ephemeral port,
        # then waits. A timeout must release the port by killing the group.
        grandchild = (
            "import socket,time; s=socket.socket(); "
            "s.bind(('127.0.0.1',0)); s.listen(); "
            "print('CHILD_PORT',s.getsockname()[1],flush=True); time.sleep(30)"
        )
        script = (
            "import subprocess,sys,time; "
            f"p=subprocess.Popen([sys.executable,'-u','-c',{grandchild!r}], "
            "stdout=subprocess.PIPE,text=True); "
            "print(p.stdout.readline().strip(),flush=True); time.sleep(30)"
        )
        with self.assertRaises(TimeoutError) as cm:
            run_isolated_harness([sys.executable, '-u', '-c', script],
                                 os.environ.copy(), timeout=18.0)
        match = re.search(r'CHILD_PORT (\d+)', str(cm.exception))
        self.assertIsNotNone(match, str(cm.exception))
        port = int(match.group(1))
        # Socket close is a functional, observable cleanup assertion even if
        # the OS temporarily retains a killed process as a zombie.
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as candidate:
            candidate.bind(('127.0.0.1', port))

    def test_readiness_wait_has_a_real_timeout(self):
        proc = subprocess.Popen([sys.executable, '-u', '-c', 'import time; time.sleep(30)'],
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        try:
            with self.assertRaises(TimeoutError):
                bounded_first_line(proc, 0.2)
        finally:
            proc.terminate()
            proc.wait(timeout=12)
            if proc.stdout is not None:
                proc.stdout.close()

    def test_server_exits_before_readiness_is_reported(self):
        proc = subprocess.Popen([sys.executable, '-u', '-c', 'import sys; sys.exit(7)'],
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        try:
            # Wait until the intentionally short-lived process has actually exited.
            # Otherwise a loaded CI host may time out before the child is scheduled.
            self.assertEqual(proc.wait(timeout=15), 7)
            with self.assertRaises(RuntimeError):
                bounded_first_line(proc, 1.0)
        finally:
            proc.wait(timeout=12)
            if proc.stdout is not None:
                proc.stdout.close()

    def test_forced_tcp_failure_reaps_child(self):
        self._assert_cleanup('tcp')

    def test_forced_udp_failure_reaps_child(self):
        self._assert_cleanup('udp')

    def test_forced_http_failure_stops_thread(self):
        self._assert_cleanup('http')

    def _assert_cleanup(self, stage: str):
        result = self.execute(extra_env={'P0_TEST_INJECT_FAILURE': stage})
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn('injected', result.stderr)
        if stage == 'http':
            self.assertIn('CLEANUP http stopped=True', result.stdout)
        else:
            match = re.search(rf'CLEANUP {stage} pid=(\d+) reaped=True', result.stdout)
            self.assertIsNotNone(match, result.stdout)
            pid = int(match.group(1))
            with self.assertRaises(ProcessLookupError):
                os.kill(pid, 0)


if __name__ == '__main__':
    unittest.main(verbosity=2)
