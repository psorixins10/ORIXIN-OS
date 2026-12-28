# Installer

Builds `INSTALL.EFI`. Today it prints its name and version, waits for a key and returns. It installs nothing.

## Testing

The boot test starts it in place of the loader and checks its banner. `tests/run-qemu.sh`, `.ps1` open it in a QEMU window for a manual check.

## Limitations

No installation logic exists. The manual launchers were not run after the move.
