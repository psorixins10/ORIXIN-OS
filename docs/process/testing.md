# Testing

## Levels

| Level | Where | Catches | Does not catch |
| --- | --- | --- | --- |
| Warnings as errors | `tools/quality/src/check_c_syntax.py` | Type and format mistakes | Wrong behavior |
| Structure check | `tools/quality/src/check_structure.py` | Layout, licenses, links | Code defects |
| Unit tests | `<component>/tests/unit/*.c` | Logic errors in one module | Hardware behavior |
| Boot menu host tests | `boot/uefi-loader/tests/host/` | Menu and boot-info logic | Real firmware |
| Rust tests | `display/*/tests/` | Display library logic | Kernel integration |
| Boot test | `tests/integration/` | It builds, boots and initializes in QEMU | Most drivers' error paths, real hardware |
| Hardware | Your machine | Firmware and device quirks | Repeatability |

## Run

```sh
python3 tools/quality/src/run_tests.py --quick   # no cross build or QEMU
python3 tools/quality/src/run_tests.py           # everything
```

With cargo but no rustup, set `ORIXIN_RUST_TOOLCHAIN=` (empty) and provide a
toolchain that accepts `build-std`.

## Add a unit test

Create `<component>/tests/unit/test_<name>.c` with a `main()` that returns
non-zero on failure. Name the sources it needs, relative to the component:

```c
/* UNIT-SOURCES: src/pmm/buddy.c */
```

The runner finds it automatically. Keep logic that can be tested on a PC apart
from code that touches hardware.

## Rules for every change

- A component whose code changes also changes a test, in its own `tests/` or in
  `tests/integration/`. The contribution check enforces this.
- A bug fix has a test that fails without the fix.
- A test must be able to fail. Break the code once and watch it fail.
- The change record says what was run, the result, and what was not tested.
  Never write "tested" for something you did not run.
