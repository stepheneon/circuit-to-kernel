"""Inspect fixed-width integer bits and network-order floating-point bytes."""

import struct


def to_binary(value: int, width: int = 8) -> str:
    """Return the low `width` bits of an integer as a binary string."""
    mask = (1 << width) - 1
    return format(value & mask, f'0{width}b')


def twos_complement_decode(bits: str) -> int:
    """Interpret a binary string as a two's-complement signed integer."""
    value = int(bits, 2)
    width = len(bits)
    return value - (1 << width) if bits[0] == '1' else value


def float32_bytes(value: float) -> str:
    """Encode a Python float as network-order IEEE 754 binary32 bytes."""
    return ' '.join(f'{b:02x}' for b in struct.pack('!f', value))


if __name__ == '__main__':
    for n in [5, -5, 127, -128]:
        print(n, to_binary(n, 8))
    print('11111011 ->', twos_complement_decode('11111011'))
    print('float32 3.5 ->', float32_bytes(3.5))
