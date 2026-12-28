# x86-64 architecture

Kernel entry, GDT and TSS, IDT, IRQ dispatch, exception stubs, port I/O. Notes: [descriptor tables](docs/descriptor-tables.md).

## Testing

Boot test checks that GDT and IDT load and the timer interrupt is set up.

## Limitations

Exception paths are never triggered by a test. 8259 PIC only; no APIC.
