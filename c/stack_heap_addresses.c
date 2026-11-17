#include <stdio.h>
#include <stdlib.h>

/* Compare the addresses and values of automatic and allocated objects. */
int main(void) {
    int stack_value = 7;
    int *heap_value = malloc(sizeof *heap_value);
    if (!heap_value) {
        return 1;
    }

    *heap_value = 42;
    printf("stack address=%p value=%d\n", (void *)&stack_value, stack_value);
    printf("heap address=%p value=%d\n", (void *)heap_value, *heap_value);
    free(heap_value);
}
