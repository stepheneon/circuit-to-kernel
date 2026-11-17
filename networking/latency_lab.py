"""Measure a local TCP request round trip, not Internet latency."""

import socket
import time
import threading

HOST = '127.0.0.1'


def server(sock):
    """Accept one connection and return a single-byte response."""
    c, _ = sock.accept()
    c.recv(1)
    c.sendall(b'x')
    c.close()
    sock.close()


def once():
    """Measure one local connection, request, and response in milliseconds."""
    s = socket.socket()
    s.bind((HOST, 0))
    s.listen()
    port = s.getsockname()[1]
    threading.Thread(target=server, args=(s,), daemon=True).start()

    t = time.perf_counter_ns()
    c = socket.create_connection((HOST, port))
    c.sendall(b'x')
    c.recv(1)
    c.close()
    return (time.perf_counter_ns() - t) / 1e6


if __name__ == '__main__':
    print(f'localhost round trip: {once():.3f} ms')
