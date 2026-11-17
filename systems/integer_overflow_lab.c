#include <limits.h>
#include <stdio.h>

/* Show defined unsigned wraparound and explain signed-overflow behavior. */
int main(void) {
    unsigned int u = UINT_MAX;
    printf("UINT_MAX=%u then +1=%u\n", u, u + 1u);
    printf("Do not intentionally overflow signed int: signed overflow is undefined behavior in C.\n");
}
