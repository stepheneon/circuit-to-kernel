Assembly lab sequence
=====================

1. `systems/source_to_assembly.c` - tiny C source.
2. `assembly/generate_assembly.sh` - compile with `-S` at O0 and O2.
3. `assembly/calling_convention_demo.c` - inspect parameters/local variables and generated stack frame.
4. `assembly/sum_x86_64.s` + `sum_driver.c` - hand-written System V x86-64 function linked with C.

Explain-back target: source -> compiler -> assembly -> assembler/object -> linker -> executable; registers; `rsp`; function call/return; argument registers; stack frame; why optimized output differs.
