# Kernel

Links the kernel modules and drivers into `kernel.elf`. Modules: [arch](arch/x86_64/README.md), [core](core/README.md), [lib](lib/README.md), [log](log/README.md), [console](console/README.md), [shell](shell/README.md), [mm](mm/README.md).

## Testing

Boot test.

## Limitations

The linker reports an executable-stack warning from `exception_handlers.asm` (present before the restructure).
