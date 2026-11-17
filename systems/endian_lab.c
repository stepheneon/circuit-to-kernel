#include <stdint.h>
#include <stdio.h>

/* Inspect a fixed-width integer's byte order in memory. */
int main(void) {
    uint32_t x = 0x01020304u;
    unsigned char *p = (unsigned char *)&x;

    printf("bytes: %02x %02x %02x %02x\n", p[0], p[1], p[2], p[3]);
    printf("endianness=%s\n", p[0] == 4 ? "little" : "big");
}
