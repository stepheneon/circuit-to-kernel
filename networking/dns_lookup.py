"""Resolve a few hostnames with the system DNS configuration."""

import socket


for name in ['localhost', 'example.com']:
    try:
        print(name, '->', socket.getaddrinfo(name, 80, type=socket.SOCK_STREAM)[0][4][0])
    except socket.gaierror as e:
        print(name, 'lookup failed:', e)
