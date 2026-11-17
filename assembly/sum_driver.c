#include <stdio.h>
#include <stddef.h>
int sum_ints(const int *values, size_t n);
int main(void){int a[]={2,3,5,7}; printf("sum=%d\n", sum_ints(a,4)); return 0;}
