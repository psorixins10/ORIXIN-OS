# Boot tests

`src/boot_test.py` boots the image in QEMU four ways: debug, normal, installer and test application. Serial logs go to `build/boot-test/`.

## Testing

Run by `run_tests.py`, or `cmake --build build --target boot-test`.

## Limitations

The boot menu gives no serial signal, so key timing uses retries. 256 MiB, one CPU, no USB devices. Does not check what is on screen.
