.text
    .globl sum_ints
    .type sum_ints, @function
sum_ints:
    xorl %eax, %eax
    xorl %ecx, %ecx
.Lloop:
    cmpq %rsi, %rcx
    jge .Ldone
    addl (%rdi,%rcx,4), %eax
    incq %rcx
    jmp .Lloop
.Ldone:
    ret
