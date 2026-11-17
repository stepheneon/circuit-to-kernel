"""Length-prefixed application framing for TCP byte streams."""

import struct


def frame(payload: bytes) -> bytes:
    """Prefix payload bytes with their four-byte network-order length."""
    return struct.pack('!I', len(payload)) + payload


def parse(buf: bytes) -> bytes:
    """Decode one complete frame; reject an incomplete header or payload."""
    if len(buf) < 4:
        raise ValueError('incomplete header')

    n = struct.unpack('!I', buf[:4])[0]
    if len(buf) - 4 < n:
        raise ValueError('incomplete payload')
    return buf[4:4 + n]


if __name__ == '__main__':
    x = frame(b'hello')
    print(x.hex())
    print(parse(x).decode())
