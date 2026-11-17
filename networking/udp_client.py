"""Send a datagram to the locally configured UDP echo server."""

import os
import socket

HOST = '127.0.0.1'
PORT = int(os.environ.get('P0_UDP_ECHO_PORT', '39002'))

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.settimeout(2)
    s.sendto(b'udp hello', (HOST, PORT))
    data, _ = s.recvfrom(4096)
    print(data.decode())
