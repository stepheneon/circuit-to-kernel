"""Send one request to the local TCP echo server."""

import os
import socket

HOST = '127.0.0.1'
PORT = int(os.environ.get('P0_TCP_ECHO_PORT', '65432'))

with socket.create_connection((HOST, PORT), timeout=5) as sock:
    sock.sendall(b'hello systems')
    print(sock.recv(1024).decode())
