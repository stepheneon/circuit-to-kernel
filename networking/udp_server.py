"""Handle one local UDP echo request and uppercase its payload."""

import os
import socket

HOST = '127.0.0.1'
PORT = int(os.environ.get('P0_UDP_ECHO_PORT', '39002'))

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind((HOST, PORT))
    print(f'listening on {HOST}:{s.getsockname()[1]}', flush=True)
    data, addr = s.recvfrom(4096)
    s.sendto(data.upper(), addr)
