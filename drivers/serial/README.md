# Serial driver

Polled COM1 transmit, 115200 8N1: `serial_init`, `serial_write_char`, `serial_write`.

## Testing

Every boot test reads its output.

## Limitations

Transmit only; no receive or interrupts. The absent-UART timeout is untested.
