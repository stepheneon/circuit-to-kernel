#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char name[32];
    int score;
} Record;

static int sum_array(const int *values, size_t n) {
    int total = 0;
    for (size_t i = 0; i < n; ++i) total += values[i];
    return total;
}

static int *make_squares(size_t n) {
    int *data = malloc(n * sizeof(*data));
    if (!data) return NULL;
    for (size_t i = 0; i < n; ++i) data[i] = (int)(i * i);
    return data;
}

int main(void) {
    int stack_values[] = {1, 2, 3, 4, 5};
    printf("sum=%d\n", sum_array(stack_values, 5));

    int *heap_values = make_squares(6);
    if (!heap_values) {
        fprintf(stderr, "allocation failed\n");
        return 1;
    }
    printf("squares:");
    for (size_t i = 0; i < 6; ++i) printf(" %d", heap_values[i]);
    printf("\n");
    free(heap_values);
    heap_values = NULL;

    Record record = {"foundation-lab", 100};
    printf("record=%s score=%d\n", record.name, record.score);

    FILE *fp = fopen("build/c_output.txt", "w");
    if (fp) {
        fprintf(fp, "C file I/O works.\n");
        fclose(fp);
    }
    return 0;
}
