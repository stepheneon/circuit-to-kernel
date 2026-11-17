#define _POSIX_C_SOURCE 200809L

#include <ctype.h>
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/types.h>

static int add_checked(long *total, long value)
{
    if ((value > 0 && *total > LONG_MAX - value) ||
        (value < 0 && *total < LONG_MIN - value)) {
        return 0;
    }

    *total += value;
    return 1;
}

static int sum_line(const char *line, long *total)
{
    const char *cursor = line;

    while (*cursor != '\0') {
        while (isspace((unsigned char)*cursor)) {
            ++cursor;
        }
        if (*cursor == '\0') {
            break;
        }

        errno = 0;
        char *end = NULL;
        const long value = strtol(cursor, &end, 10);

        if (errno == ERANGE || end == cursor) {
            return 0;
        }
        if (*end != '\0' && !isspace((unsigned char)*end)) {
            return 0;
        }
        if (!add_checked(total, value)) {
            return 0;
        }

        cursor = end;
    }

    return 1;
}

int main(int argc, char **argv)
{
    if (argc != 2) {
        fprintf(stderr, "usage: %s FILE\n", argv[0]);
        return 2;
    }

    FILE *input = fopen(argv[1], "r");
    if (input == NULL) {
        perror("fopen");
        return 3;
    }

    char *line = NULL;
    size_t capacity = 0;
    long total = 0;
    int status = 0;
    ssize_t length = 0;

    while ((length = getline(&line, &capacity, input)) != -1) {
        if (memchr(line, '\0', (size_t)length) != NULL ||
            !sum_line(line, &total)) {
            fprintf(stderr, "input contains an invalid integer or an overflowing sum\n");
            status = 4;
            break;
        }
    }

    if (status == 0 && ferror(input)) {
        perror("reading input");
        status = 5;
    }

    free(line);
    if (fclose(input) != 0 && status == 0) {
        perror("fclose");
        status = 5;
    }

    if (status != 0) {
        return status;
    }

    printf("sum=%ld\n", total);
    return 0;
}
