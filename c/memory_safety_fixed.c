#include <stdio.h>
#include <stdlib.h>

/* Allocate a short integer array, initialize it, and release its storage. */
int main(void) {
    size_t n = 4;
    int *a = calloc(n, sizeof *a);
    if (!a) {
        return 1;
    }

    for (size_t i = 0; i < n; i++) {
        a[i] = (int)i;
    }
    printf("last=%d\n", a[n - 1]);

    free(a);
    a = NULL;
    return 0;
}
