# Boot protocol

The `ORIXIN_BOOT_INFO` structure the loader passes to the kernel (`include/orixin/boot/boot_info.h`). Details: [boot-protocol.md](docs/boot-protocol.md).

## Testing

Layout is guarded by `_Static_assert`; the loader host tests fill the structure; the boot test reads it back through kernel logs.

## Limitations

A change here affects loader and kernel together and needs an RFC.
