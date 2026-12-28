#!/usr/bin/env python3
"""
ORIXIN OS
x86-64 Operating System

Copyright (c) 2026 ORIXIN OS Contributors

Author:     Parav Sharma (PSOrixins)
Contact:    psorixins@gmail.com

Licensed under the Apache License, Version 2.0.
See the LICENSE file in the project root for details.

SPDX-License-Identifier: Apache-2.0

C syntax-checking utility for the ORIXIN OS bootloader and kernel.
"""

from __future__ import annotations

import os
import shlex
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]

KERNEL_MODULES = [
    path for path in [*ROOT.glob("kernel/*"), ROOT / "kernel/arch/x86_64",
                      *ROOT.glob("drivers/*")]
    if (path / "src").is_dir()
]

WARNINGS = [
    "-Wall",
    "-Wextra",
    "-Wformat=2",
    "-Wundef",
    "-Wstrict-prototypes",
    "-Werror",
]


def command_from_env(variable: str, fallback: str) -> list[str]:
    """
    Resolve a compiler command from an environment variable.

    The fallback is used when the variable is not defined. Compiler
    arguments are parsed using shell-style quoting.
    """
    value = os.environ.get(variable, fallback)
    parts = shlex.split(value, posix=(os.name != "nt"))

    if not parts or not shutil.which(parts[0]):
        raise RuntimeError(
            f"Compiler '{value}' (from {variable}) was not found on PATH."
        )

    return parts


def check_sources(
    label: str,
    sources: list[Path],
    compiler: list[str],
    flags: list[str],
) -> None:
    """
    Run syntax-only compilation for each source file.

    Paths are passed relative to the repository root so compiler
    invocations remain independent of the caller's working directory.
    """
    print(f"[check-c] {label}: {len(sources)} source file(s)")

    for source in sources:
        command = compiler + flags + [
            "-fsyntax-only",
            str(source.relative_to(ROOT)),
        ]

        subprocess.run(command, cwd=ROOT, check=True)


def main() -> int:
    """Run kernel and UEFI source syntax checks."""
    try:
        windows = os.name == "nt"

        boot_cc = command_from_env(
            "BOOT_CC",
            "x86_64-w64-mingw32-gcc",
        )

        kernel_cc = command_from_env(
            "KERNEL_CC",
            "clang" if windows else "gcc",
        )

        kernel_target = shlex.split(
            os.environ.get(
                "KERNEL_TARGET_FLAGS",
                "--target=x86_64-unknown-elf -fuse-ld=lld"
                if windows
                else "",
            ),
            posix=(os.name != "nt"),
        )

        kernel_sources = sorted(
            path
            for module in KERNEL_MODULES
            for path in (module / "src").rglob("*.c")
        )

        boot_sources = sorted(
            (ROOT / "boot/uefi-loader/src").rglob("*.c")
        )
        boot_sources += sorted((ROOT / "installer/src").rglob("*.c"))
        boot_sources.append(ROOT / "boot/uefi-loader/tests/chainload/test_app.c")

        include_flags = [
            f"-I{(path / 'include').relative_to(ROOT).as_posix()}"
            for path in [ROOT / "boot/protocol", ROOT / "boot/uefi-api",
                         ROOT / "display/ffi", *KERNEL_MODULES]
        ]

        check_sources(
            "Checking kernel C sources",
            kernel_sources,
            kernel_cc,
            kernel_target
            + [
                "-std=gnu11",
                "-ffreestanding",
                "-fno-pie",
                "-fno-stack-protector",
                "-mno-red-zone",
            ]
            + WARNINGS
            + include_flags,
        )

        check_sources(
            "Checking UEFI bootloader and EFI test C sources",
            boot_sources,
            boot_cc,
            [
                "-std=gnu11",
                "-fshort-wchar",
                "-ffreestanding",
            ]
            + WARNINGS
            + [
                "-Iboot/protocol/include",
                "-Iboot/uefi-api/include",
                "-Iboot/uefi-loader/include",
                "-Iinstaller/include",
            ],
        )

        print("[check-c] All C syntax checks passed.")
        return 0

    except (RuntimeError, subprocess.CalledProcessError) as error:
        print(f"[check-c] error: {error}", file=sys.stderr)

        if isinstance(error, subprocess.CalledProcessError):
            return error.returncode

        return 1


if __name__ == "__main__":
    raise SystemExit(main())