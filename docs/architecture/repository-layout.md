# Repository layout

```text
boot/
  protocol/        boot information shared by loader and kernel
  uefi-api/        UEFI type and protocol declarations
  uefi-loader/     BOOTX64.EFI
installer/         INSTALL.EFI
kernel/
  arch/x86_64/     entry, GDT, IDT, port I/O
  core/            kernel_main, panic, linker script
  lib/             string and format routines
  log/             logging and printk
  console/         framebuffer text console
  shell/           debug shell
  mm/              memory map and physical memory
drivers/           serial, pic, pit, ps2, xhci
display/           display protocol (Rust)
tools/             devtool, quality, iso-builder, usb-writer
tests/integration/ boot tests of the whole system
cmake/             build helpers and toolchains
docs/              project-wide documentation
changes/           one change record per pull request
```

## Anatomy of a component

```text
<component>/
  include/         public headers (other components include only these)
  src/             implementation
  tests/           tests of this component
  docs/            design notes, when needed
  licenses/        only when something in it is not Apache-2.0
  CMakeLists.txt
  README.md        purpose, testing, limitations
  CHANGELOG.md
```

A directory with a `CHANGELOG.md` is a component. There is no top-level `src/`.
Components only have the folders they need: header-only ones have no `src/`.

To add one, write an [RFC](../rfcs/README.md), create these files, add it to the
root `CMakeLists.txt` (or `kernel/CMakeLists.txt`) and link its changelog from
the root `CHANGELOG.md`.
