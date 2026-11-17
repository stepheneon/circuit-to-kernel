#ifndef CIRCUIT_TO_KERNEL_SWAP_POINTERS_H
#define CIRCUIT_TO_KERNEL_SWAP_POINTERS_H

/* Exchange two integer values in constant time and space.
 * NULL pointers and identical pointers are accepted as no-ops.
 * Callers coordinate concurrent access to shared targets.
 */
void swap(int *first, int *second);

#endif
