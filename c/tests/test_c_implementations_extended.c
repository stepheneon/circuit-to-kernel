#ifdef NDEBUG
#undef NDEBUG
#endif

#include "debug_bounds.h"
#include "heap_copy.h"
#include "struct_record.h"
#include "swap_pointers.h"

#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
#include <string.h>

static void test_student_record(void)
{
    Student student = {"Ada", 59};
    assert(passed(student) == 0);
    student.score = 60;
    assert(passed(student) == 1);
    student.score = 100;
    assert(passed(student) == 1);
    assert(strcmp(student.name, "Ada") == 0);
}

static void test_pointer_swap(void)
{
    int first = -4;
    int second = 0;
    swap(&first, &second);
    assert(first == 0 && second == -4);
    swap(&first, &second);
    assert(first == -4 && second == 0);
    swap(&first, &first);
    assert(first == -4);
    swap(NULL, &second);
    assert(second == 0);
}

static void test_heap_copy(void)
{
    const int source[] = {-8, 0, 21};
    int *copy = heap_copy(source, 3);
    assert(copy != NULL && copy != source);
    for (size_t index = 0; index < 3; ++index) {
        assert(copy[index] == source[index]);
    }

    int mutable_source[] = {-8, 0, 21};
    free(copy);
    copy = heap_copy(mutable_source, 3);
    assert(copy != NULL);
    mutable_source[0] = 999;
    assert(copy[0] == -8);
    free(copy);

    assert(heap_copy(source, 0) == NULL);
    assert(heap_copy(NULL, 3) == NULL);
    assert(heap_copy(source, SIZE_MAX) == NULL);
}

static void test_array_sum(void)
{
    const int source[] = {-8, 0, 21};
    assert(sum_ints(source, 0) == 0);
    assert(sum_ints(source, 1) == -8);
    assert(sum_ints((const int[]){1, 2, 3}, 3) == 6);
    assert(sum_ints((const int[]){-5, 5, -9, 9}, 4) == 0);
}

int main(void)
{
    test_student_record();
    test_pointer_swap();
    test_heap_copy();
    test_array_sum();
    return 0;
}
