"""Send a minimal HTTP/1.0 request to a separately started local server."""

import socket
import sys

host = '127.0.0.1'
port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000

with socket.create_connection((host, port), timeout=2) as s:
    s.sendall(f"GET / HTTP/1.0\r\nHost: {host}\r\n\r\n".encode())
    data = b''
    while True:
        chunk = s.recv(4096)
        if not chunk:
            break
        data += chunk

print(data.decode(errors='replace').split('\r\n\r\n', 1)[0])
