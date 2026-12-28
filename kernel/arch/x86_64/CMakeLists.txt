# ORIXIN OS
# Copyright (c) 2026 ORIXIN OS Contributors
# SPDX-License-Identifier: Apache-2.0

orixin_kernel_module(
    SOURCES
        src/gdt/gdt.c
        src/idt/idt.c
        src/idt/irq.c
        src/idt/exception.c
    ASM
        src/boot/kernel_entry.asm
        src/io/port_io.asm
        src/panic/register_capture.asm
        src/gdt/gdt_load.asm
        src/gdt/gdt_read.asm
        src/idt/idt_load.asm
        src/idt/exception_handlers.asm)
