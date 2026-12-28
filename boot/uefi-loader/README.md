# UEFI boot loader

Builds `BOOTX64.EFI`: boot menu, ELF loading, boot information, `ExitBootServices`, kernel entry. Design: [boot process](docs/boot-process.md), [boot menu](docs/boot-menu.md). Third-party font data: [licenses/](licenses/README.md).

Regenerate fonts with `tools/gen_ui_font.py` (usage is in the script).

## Testing

`sh tests/host/run.sh` (menu and boot information, on a PC). The boot test covers normal and debug boot. `tests/chainload/` is a small application for testing chain-loading by hand.

## Limitations

No unit tests for the ELF loader, device discovery or `ExitBootServices` retry. Malformed or missing kernels are not tested. Chain-loading from the menu is not automated.
