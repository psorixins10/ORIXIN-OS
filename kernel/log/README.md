# Logging

Per-component ring buffers (`KLOG_*`) and `printk`.

## Testing

The boot test reads every log over serial.

## Limitations

No unit tests: ring wrap-around, filtering and use from interrupts are untested.
