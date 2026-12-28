# Memory management

Validates the UEFI memory map and registers usable RAM with a buddy allocator (4 KiB frames, orders 0 to 10, from 1 MiB to 4 GiB). Also a memory-map dump into the log.

## Testing

`tests/unit/test_buddy.c` covers region registration, alignment, limits and overlap. The boot test checks initialization.

## Limitations

Initialization only: no allocate or free. No unit test for `memory_init.c`. No virtual memory, heap or SMP locking.
