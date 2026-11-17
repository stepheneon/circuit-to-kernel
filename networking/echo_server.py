"""Serve one loopback TCP client, echoing each received byte chunk."""

import os
import socket

HOST = '127.0.0.1'
PORT = int(os.environ.get('P0_TCP_ECHO_PORT', '65432'))

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(1)
    print(f'listening on {HOST}:{server.getsockname()[1]}', flush=True)
    conn, addr = server.accept()
    with conn:
        print('connected by', addr)
        while data := conn.recv(1024):
            conn.sendall(data)
