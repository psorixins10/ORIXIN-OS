# UEFI API declarations

The project's own UEFI types, protocols and service tables. Only what the loader, installer and test app use. Notes: [memory-map.md](docs/memory-map.md).

## Testing

Compiled by every UEFI program; no tests of its own.

## Limitations

Hand-written subset of the specification. Member order and offsets are not automatically verified.
