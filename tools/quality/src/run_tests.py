#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""
Run every test in the repository.

  run_tests.py --quick   checks and host tests (no cross build, no QEMU)
  run_tests.py           the above, then build the OS and boot it in QEMU

ORIXIN_RUST_TOOLCHAIN selects the rustup toolchain (default: nightly).
Set it to an empty string to use cargo as installed.
"""

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from common import ROOT, walk

TOOLCHAIN = os.environ.get("ORIXIN_RUST_TOOLCHAIN", "nightly")
PY = sys.executable
results: list[tuple[str, str]] = []


def step(name: str, command: list[str], cwd: Path = ROOT) -> bool:
    print(f"\n=== {name}", flush=True)
    try:
        ok = subprocess.run(command, cwd=cwd).returncode == 0
    except FileNotFoundError as error:
        print(f"missing tool: {error.filename}")
        ok = False
    results.append((name, "PASS" if ok else "FAIL"))
    return ok


def unit_tests() -> None:
    """Build and run every <component>/tests/unit/*.c with the host GCC."""
    compiler = os.environ.get("HOST_CC", "gcc")
    includes = [f"-I{p}" for p in sorted(
        [*ROOT.glob("kernel/*/include"), *ROOT.glob("drivers/*/include"),
         ROOT / "boot/protocol/include"])]

    for test in (p for p in walk(ROOT)
                 if p.suffix == ".c" and p.parent.name == "unit"
                 and p.parent.parent.name == "tests"):
        module = test.parents[2]
        marker = test.read_text(encoding="utf-8").split("UNIT-SOURCES:")[1]
        sources = [str(module / s)
                   for s in marker.splitlines()[0].split()]
        name = f"unit {test.relative_to(ROOT).as_posix()}"
        with tempfile.TemporaryDirectory() as directory:
            binary = str(Path(directory) / "test")
            if step(f"{name} (build)",
                    [compiler, "-std=gnu11", "-Wall", "-Wextra", "-Werror",
                     *includes, str(test), *sources, "-o", binary]):
                step(name, [binary])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    arguments = parser.parse_args()

    step("structure", [PY, "tools/quality/src/check_structure.py"])
    step("checker unit tests",
         [PY, "-m", "unittest", "discover", "-s", "tools/quality/tests"])
    step("C warnings are errors",
         [PY, "tools/quality/src/check_c_syntax.py"])
    unit_tests()

    if os.name == "nt" or not shutil.which("sh"):
        results.append(("boot menu host tests", "SKIP (needs Linux)"))
    else:
        step("boot menu host tests",
             ["sh", "boot/uefi-loader/tests/host/run.sh"])

    cargo = ["cargo"] + ([f"+{TOOLCHAIN}"] if TOOLCHAIN else [])
    step("Rust host tests", [*cargo, "host-test"], ROOT / "display")

    if not arguments.quick:
        configure = ["cmake", "--preset", "default",
                     f"-DORIXIN_RUST_TOOLCHAIN={TOOLCHAIN}"]
        if step("configure", configure) and \
                step("build", ["cmake", "--build", "build",
                               "--target", "esp", "efi-test"]):
            step("QEMU boot test", [PY, "tests/integration/src/boot_test.py"])

    print("\n=== summary")
    for name, result in results:
        print(f"{result:5} {name}")
    return 1 if any(r == "FAIL" for _, r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
