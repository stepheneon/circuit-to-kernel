#include <stdio.h>
#include <stdlib.h>

int global_value = 10;

int main(void) {
    int stack_value = 20;
    int *heap_value = malloc(sizeof *heap_value);
    if (!heap_value) return 1;
    *heap_value = 30;
    printf("global=%p stack=%p heap=%p\n",
           (void*)&global_value, (void*)&stack_value, (void*)heap_value);
    free(heap_value);
    return 0;
}
