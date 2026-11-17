#include <stdio.h>
#include <stdlib.h>
#include <time.h>

/* Return the elapsed seconds between two monotonic-clock observations. */
static double secs(struct timespec a, struct timespec b) {
    return (b.tv_sec - a.tv_sec) + (b.tv_nsec - a.tv_nsec) / 1e9;
}

/* Compare row-major and column-major traversal of a contiguous matrix. */
int main(void) {
    const int n = 1024;
    int *a = calloc((size_t)n * n, sizeof *a);
    if (!a) {
        return 1;
    }

    volatile long long s = 0;
    struct timespec t1, t2;

    // Adjacent elements are visited consecutively in row-major order.
    clock_gettime(CLOCK_MONOTONIC, &t1);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            s += a[(size_t)i * n + j];
        }
    }
    clock_gettime(CLOCK_MONOTONIC, &t2);
    printf("row_major_seconds=%.6f checksum=%lld\n", secs(t1, t2), s);

    s = 0;
    // Strided column-major traversal changes the locality of accesses.
    clock_gettime(CLOCK_MONOTONIC, &t1);
    for (int j = 0; j < n; j++) {
        for (int i = 0; i < n; i++) {
            s += a[(size_t)i * n + j];
        }
    }
    clock_gettime(CLOCK_MONOTONIC, &t2);
    printf("column_major_seconds=%.6f checksum=%lld\n", secs(t1, t2), s);

    free(a);
}
