# Kernel core

`kernel_main`, panic reporting and the linker script. Notes: [exceptions and panic](docs/exceptions-and-panic.md).

## Testing

Boot test (successful path only).

## Limitations

The panic and boot-error paths are not tested. `kernel.c` mixes initialization, logging and the main loop and should be split.
