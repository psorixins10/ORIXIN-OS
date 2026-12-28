# Building

You need CMake 3.24+, Ninja, Python 3, NASM, MinGW-w64 GCC, a kernel C compiler,
mtools, and Rust **nightly** with `rust-src`. To run it: QEMU and OVMF.

## Ubuntu, Debian, WSL2

```sh
sudo apt install build-essential cmake ninja-build nasm gcc-mingw-w64-x86-64 \
    mtools qemu-system-x86 ovmf python3
rustup toolchain install nightly --component rust-src
```

## Arch Linux

```sh
sudo pacman -S base-devel cmake ninja nasm mingw-w64-gcc mtools qemu-full \
    edk2-ovmf python rustup
rustup toolchain install nightly --component rust-src
```

## Windows (MSYS2 UCRT64)

The kernel is built with Clang/LLD, the UEFI programs with MinGW GCC.

```sh
pacman -S --needed mingw-w64-ucrt-x86_64-{cmake,ninja,gcc,clang,lld,nasm,mtools,python,gdb,qemu}
```

Install rustup for Windows and make `cargo` visible on `PATH`. If OVMF is not
found, set `OVMF_CODE` to the firmware file. Native Windows has **not** been
verified since the restructure; WSL2 follows the Linux steps.

## Build and run

```sh
cmake --preset default
cmake --build build --target <target>
```

| Target | Does |
| --- | --- |
| (default) | Loader, installer, kernel |
| `esp` | FAT32 boot image in `build/esp/esp.img` |
| `run` | Boot in QEMU |
| `debug`, `debug-gdb` | QEMU waiting for GDB, and attach to it |
| `unit-test`, `boot-test` | [Tests](../process/testing.md) |
| `check-c` | C warnings as errors |
| `help-orixin` | List all targets |

Outputs are in `build/artifacts/`. Useful settings: `QEMU`, `OVMF_CODE`,
`-DORIXIN_BOOT_CC=...`, `-DORIXIN_RUST_TOOLCHAIN=...`.
