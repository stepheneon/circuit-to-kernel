"""Deterministic localhost integration test; Python standard library only.

The standalone network examples have fixed default ports. This test binds to
port 0, asks the OS for an available loopback port, and waits for a bounded READY line.
A Python context manager always reaps the child even if an assertion fails.
"""
from __future__ import annotations

from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
import re
import selectors
import subprocess
import sys
import threading
import time

ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable
STARTUP_TIMEOUT = 15.0
CLIENT_TIMEOUT = 25.0
EXIT_TIMEOUT = 8.0


def run_client(args: list[str], *, env: dict[str, str] | None = None) -> str:
    """Run a network test client with a bounded timeout and return its output."""
    started = time.monotonic()
    try:
        result = subprocess.run([PYTHON, *args], cwd=ROOT, env=env,
                                capture_output=True, text=True, timeout=CLIENT_TIMEOUT,
                                check=False)
    finally:
        print(f"TIMING client={args[0]} elapsed_s={time.monotonic() - started:.3f}", flush=True)
    if result.returncode:
        raise AssertionError(f"client failed: {args}: {result.stderr.strip()}")
    return result.stdout


def bounded_first_line(proc: subprocess.Popen[bytes], timeout: float) -> str:
    """Read one newline-terminated READY message, without a fixed sleep."""
    if proc.stdout is None:
        raise RuntimeError("child stdout was not captured")
    sel = selectors.DefaultSelector()
    buffer = bytearray()
    try:
        sel.register(proc.stdout, selectors.EVENT_READ)
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            available = sel.select(timeout=min(0.15, max(0, deadline - time.monotonic())))
            if available:
                block = os.read(proc.stdout.fileno(), 4096)
                if not block:
                    raise RuntimeError(f"server exited before readiness (exit={proc.poll()}): {buffer!r}")
                buffer.extend(block)
                if b'\n' in buffer:
                    return buffer.split(b'\n', 1)[0].decode(errors='replace').strip()
                if len(buffer) > 4096:
                    raise RuntimeError("server readiness line exceeded 4096 bytes")
            if proc.poll() is not None:
                raise RuntimeError(f"server exited before readiness (exit={proc.returncode}): {buffer!r}")
        raise TimeoutError(f"server readiness timed out after {timeout}s: {buffer!r}")
    finally:
        sel.close()


@contextmanager
def one_shot_server(label: str, filename: str, port_var: str):
    """Start and reliably stop a temporary loopback server for an integration test."""
    env = os.environ.copy()
    env[port_var] = '0'  # let the OS bind an available loopback port
    started = time.monotonic()
    proc = subprocess.Popen([PYTHON, '-u', filename], cwd=ROOT, env=env,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            stdin=subprocess.DEVNULL)
    print(f"START {label} pid={proc.pid}", flush=True)
    try:
        ready = bounded_first_line(proc, STARTUP_TIMEOUT)
        match = re.fullmatch(r"listening on 127\.0\.0\.1:(\d+)", ready)
        if not match:
            raise RuntimeError(f"unexpected {label} readiness: {ready!r}")
        port = int(match.group(1))
        print(f'TIMING {label} readiness_s={time.monotonic() - started:.3f}', flush=True)
        if not 1 <= port <= 65535:
            raise RuntimeError(f"invalid ready port: {port}")
        yield port
        try:
            status = proc.wait(timeout=EXIT_TIMEOUT)
        except subprocess.TimeoutExpired as exc:
            raise TimeoutError(f"{label} server did not exit after client") from exc
        if status:
            raise RuntimeError(f"{label} server exited with code {status}")
    finally:
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait(timeout=10)
        if proc.stdout is not None:
            proc.stdout.close()
        print(f"CLEANUP {label} pid={proc.pid} reaped={proc.poll() is not None}", flush=True)
        print(f'TIMING {label} total_s={time.monotonic() - started:.3f}', flush=True)


class QuietHandler(SimpleHTTPRequestHandler):

    def log_message(self, format: str, *args: object) -> None:
        pass


def main() -> None:
    started = time.monotonic()
    with one_shot_server('tcp', 'networking/echo_server.py', 'P0_TCP_ECHO_PORT') as port:
        if os.environ.get('P0_TEST_INJECT_FAILURE') == 'tcp':
            raise RuntimeError('injected TCP test failure')
        env = os.environ.copy()
        env['P0_TCP_ECHO_PORT'] = str(port)
        out = run_client(['networking/echo_client.py'], env=env)
        assert 'hello systems' in out, f"TCP echo mismatch: {out!r}"
        print(f'TCP echo PASS (dynamic loopback port {port})', flush=True)

    with one_shot_server('udp', 'networking/udp_server.py', 'P0_UDP_ECHO_PORT') as port:
        if os.environ.get('P0_TEST_INJECT_FAILURE') == 'udp':
            raise RuntimeError('injected UDP test failure')
        env = os.environ.copy()
        env['P0_UDP_ECHO_PORT'] = str(port)
        out = run_client(['networking/udp_client.py'], env=env)
        assert 'UDP HELLO' in out, f"UDP echo mismatch: {out!r}"
        print(f'UDP echo PASS (dynamic loopback port {port})', flush=True)

    handler = partial(QuietHandler, directory=str(ROOT))
    with ThreadingHTTPServer(('127.0.0.1', 0), handler) as httpd:
        httpd.daemon_threads = True
        thread = threading.Thread(target=httpd.serve_forever, kwargs={'poll_interval': 0.1})
        thread.start()
        try:
            if os.environ.get('P0_TEST_INJECT_FAILURE') == 'http':
                raise RuntimeError('injected HTTP test failure')
            port = httpd.server_address[1]
            out = run_client(['networking/http_request_lab.py', str(port)])
            assert '200 OK' in out, f"HTTP mismatch: {out!r}"
            print(f'HTTP lab PASS (dynamic loopback port {port})', flush=True)
        finally:
            httpd.shutdown()
            thread.join(timeout=2)
            if thread.is_alive():
                raise RuntimeError('HTTP background thread failed to stop')
            print('CLEANUP http stopped=True', flush=True)

    run_client(['networking/tcp_framing_lab.py'])
    run_client(['networking/latency_lab.py'])
    print(f'TIMING integration total_s={time.monotonic() - started:.3f}', flush=True)
    print('networking integration checks PASS', flush=True)


if __name__ == '__main__':
    try:
        main()
    except (AssertionError, OSError, RuntimeError, TimeoutError, subprocess.TimeoutExpired) as exc:
        print(f'NETWORKING FAIL: {type(exc).__name__}: {exc}', file=sys.stderr, flush=True)
        sys.exit(1)
