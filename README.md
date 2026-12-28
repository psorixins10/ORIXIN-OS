# ORIXIN OS

An experimental operating system for x86-64 UEFI machines, written from scratch
in C, assembly and Rust. It boots to a developer shell that reads kernel logs.
It has no user space, scheduler, filesystem or virtual memory management yet.

Future architecture support is planned for **ORCA-32**, a custom CPU core built
from scratch under the **ORIXIN ZERO** project.

![ORIXIN OS INTRO](docs/media/intro/orixin-os-intro.webp)

## Boot experience

The bootloader provides a graphical boot menu for selecting the available
boot modes.

<p align="center">
  <img src="docs/media/boot-menu.png" alt="ORIXIN OS boot menu" width="85%">
</p>

## Start here

| I want to | Read |
| --- | --- |
| Build and run it | [Building](docs/guides/building.md) |
| Run it on a real machine | [Running on hardware](docs/guides/running-on-hardware.md) |
| Understand how it fits together | [Architecture](docs/architecture/overview.md) |
| Find something in the tree | [Repository layout](docs/architecture/repository-layout.md) |
| Change anything | [Contributing](CONTRIBUTING.md) — applies to everyone, maintainers included |

## Quick start (Linux, WSL2)

```sh
cmake --preset default
cmake --build build --target run
```

Choose **debug mode** in the boot menu to reach the shell. A normal boot stops
at a "desktop is under development" screen.

## Test

```sh
python3 tools/quality/src/run_tests.py --quick   # checks and host tests
python3 tools/quality/src/run_tests.py           # plus build and QEMU boot
```

## Screenshots

![Debug shell](docs/media/debug-shell.png)

![Memory logs](docs/media/memory-logs.png)

An older [physical-machine boot recording](docs/media/physical-boot.webp) also
exists. The project reports successful boots on a Lenovo (Intel i5-13450HX) and
an ASUS (AMD Ryzen 9 8940HX) machine, from before the current layout.

<p align="center">
  <img src="docs/media/orixin-qemu-boot.webp" alt="ORIXIN OS qemu boot" width="85%">
</p>

## License

[Apache-2.0](LICENSE). Third-party material is listed in [NOTICE](NOTICE).