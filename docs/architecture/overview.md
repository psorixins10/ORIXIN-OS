# Architecture

```text
UEFI firmware
  └─ BOOTX64.EFI          boot/uefi-loader
       reads \boot\kernel.elf, collects boot information,
       calls ExitBootServices, jumps to the kernel
          └─ kernel.elf   kernel/ + drivers/ + display/
```

The loader and kernel share one structure, `ORIXIN_BOOT_INFO`, defined by
[boot/protocol](../../boot/protocol/README.md). The loader is built with the
Microsoft x64 calling convention; it calls the kernel with the System V one.

## Kernel start-up

The order is in `kernel/core/src/kernel.c`; treat the code as the truth.

1. Serial port and validation of the boot information.
2. Framebuffer and text console.
3. GDT and TSS, then IDT.
4. Display library link check.
5. Memory map import into the physical allocator.
6. A normal boot stops at the "desktop under development" screen.
7. A debug boot starts the PIC, the 100 Hz timer, PS/2 and USB, then the shell,
   enables interrupts and polls for input.

## Not implemented

Virtual memory, page allocation and freeing (only initialization exists), heap,
processes, scheduler, system calls, filesystem, SMP and networking.

Ideas for these are in [research](../research/README.md). They are proposals.
