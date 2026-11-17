#ifndef CIRCUIT_TO_KERNEL_STRUCT_RECORD_H
#define CIRCUIT_TO_KERNEL_STRUCT_RECORD_H

typedef struct {
    char name[32];
    int score;
} Student;

/* Return 1 if the student's score is at least 60, otherwise 0.
 * This operation is constant-time and does not allocate memory.
 */
int passed(Student student);

#endif
