#include <stdio.h>

static void swap_ints(int *a, int *b) {
    int tmp = *a;
    *a = *b;
    *b = tmp;
}

static void increment_all(int *values, size_t n) {
    for (size_t i = 0; i < n; ++i) values[i] += 1;
}

int main(void) {
    int a = 7, b = 42;
    swap_ints(&a, &b);
    printf("a=%d b=%d\n", a, b);
    int values[] = {1, 2, 3};
    increment_all(values, 3);
    printf("values=%d,%d,%d\n", values[0], values[1], values[2]);
    return 0;
}
