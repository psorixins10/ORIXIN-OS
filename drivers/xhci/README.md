# xHCI driver

Polled USB 3 host controller support for keyboards and mice.

## Testing

**None.** The boot test machine has no USB controller and reports 0 devices.

## Limitations

Treat as unverified. Next step: a boot test case with `-device qemu-xhci -device usb-kbd`.
