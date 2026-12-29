#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""
Boot the built OS in QEMU and check what arrives on the serial port.

Cases:
  debug      pick debug mode, run "log show all --serial", check the logs
  normal     let the menu time out, check the normal-boot screen is reached
  missing-kernel
             delete the kernel; expect an error and a return to firmware
  installer  start INSTALL.EFI in place of the loader
  efi-app    start TEST.EFI in place of the loader

The ESP image is never modified: QEMU runs with -snapshot, and the last
two cases work on a copy.
"""

import argparse
import json
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools" / "devtool" / "src"))

import orixin  # noqa: E402  (tool and firmware discovery)

REQUIRED = [
    "boot protocol 0.2, mode debug",
    "GDT and TSS loaded",
    "IDT loaded",
    "display library linked",
    "memory map initialized",
    "buddy allocator initialized",
    "timer started at 100 Hz",
    "PS/2 keyboard scanning enabled",
    "ORIXIN OS: READY to launch",
]
FORBIDDEN = re.compile(r"BOOT ERROR|\] ERROR |KERNEL PANIC")


class Machine:
    def __init__(self, esp: Path, log: Path):
        self.log = log
        log.unlink(missing_ok=True)
        with socket.socket() as probe:
            probe.bind(("127.0.0.1", 0))
            port = probe.getsockname()[1]
        self.process = subprocess.Popen([
            orixin.tool("qemu-system-x86_64", "QEMU"),
            "-m", "256", "-display", "none",
            "-device", "VGA,edid=on,xres=1920,yres=1080",
            "-drive", "if=pflash,format=raw,readonly=on,"
                      f"file={orixin.find_firmware()}",
            "-drive", f"format=raw,file={esp}", "-snapshot",
            "-serial", f"file:{log}",
            "-qmp", f"tcp:127.0.0.1:{port},server=on,wait=off"])
        for _ in range(100):
            try:
                connection = socket.create_connection(("127.0.0.1", port))
                break
            except OSError:
                time.sleep(0.1)
        else:
            self.process.kill()
            raise RuntimeError("QEMU did not open its control socket")
        self.stream = connection.makefile("rw")
        self.stream.readline()
        self.command("qmp_capabilities")

    def command(self, name, **arguments):
        self.stream.write(json.dumps(
            {"execute": name, "arguments": arguments}) + "\n")
        self.stream.flush()
        while True:
            reply = json.loads(self.stream.readline())
            if "return" in reply or "error" in reply:
                return reply

    def key(self, code):
        self.command("send-key", keys=[{"type": "qcode", "data": code}])
        time.sleep(0.15)

    def text(self) -> str:
        if not self.log.is_file():
            return ""
        return self.log.read_text(errors="replace")

    def wait(self, marker: str, seconds: float) -> bool:
        end = time.time() + seconds
        while time.time() < end:
            if marker in self.text():
                return True
            time.sleep(0.2)
        return False

    def close(self):
        self.process.kill()
        self.process.wait()


def debug_case(esp: Path, log: Path) -> list[str]:
    # The menu gives no serial signal, so try a few delays before the key.
    for delay in (2.0, 1.0, 3.5):
        machine = Machine(esp, log)
        try:
            if not machine.wait("BdsDxe: starting", 90):
                return ["firmware never started the loader"]
            time.sleep(delay)
            machine.key("down")
            time.sleep(0.5)
            machine.key("ret")
            if not machine.wait("kernel loaded successfully", 60):
                continue
            if machine.wait("desktop is under development", 5):
                continue            # missed the menu; booted normally

            for wait in (4, 8, 15):
                time.sleep(wait)
                machine.key("ret")
                for char in "log show all --serial":
                    machine.key({" ": "spc", "-": "minus"}.get(char, char))
                machine.key("ret")
                if machine.wait("READY to launch", 20):
                    break
            time.sleep(3)
            text = machine.text()
            problems = [f"missing: {m}" for m in REQUIRED if m not in text]
            problems += [f"unexpected: {line.strip()}"
                         for line in text.splitlines()
                         if FORBIDDEN.search(line)]
            return problems
        finally:
            machine.close()
    return ["could not reach debug mode in three attempts"]


def marker_case(esp: Path, log: Path, marker: str) -> list[str]:
    machine = Machine(esp, log)
    try:
        if machine.wait(marker, 90):
            return []
        return [f"missing: {marker}"]
    finally:
        machine.close()


def missing_kernel_case(esp: Path, log: Path, work: Path) -> list[str]:
    """Without a kernel the loader must say so, then return to firmware."""
    copy = work / "no-kernel.img"
    shutil.copy(esp, copy)
    subprocess.run([orixin.tool("mdel", "MDEL"), "-i", str(copy),
                    "::/boot/kernel.elf"], check=True)
    machine = Machine(copy, log)
    try:
        if not machine.wait("ORIXIN boot failed", 90):
            return ["the loader did not report the missing kernel"]
        before = len(machine.text())
        time.sleep(1)
        machine.key("ret")
        end = time.time() + 30
        while time.time() < end:
            if "BdsDxe: failed to start" in machine.text()[before:]:
                return []
            time.sleep(0.2)
        return ["the loader did not return to the firmware"]
    finally:
        machine.close()


def replaced_loader(esp: Path, application: Path, work: Path) -> Path:
    copy = work / f"{application.stem}.img"
    shutil.copy(esp, copy)
    subprocess.run([orixin.tool("mcopy", "MCOPY"), "-o", "-i", str(copy),
                    str(application), "::/EFI/BOOT/BOOTX64.EFI"], check=True)
    return copy


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--esp-image", type=Path, default=orixin.ESP_IMAGE)
    parser.add_argument("--log-dir", type=Path,
                        default=ROOT / "build" / "boot-test")
    arguments = parser.parse_args()

    esp = arguments.esp_image.resolve()
    logs = arguments.log_dir.resolve()
    artifacts = ROOT / "build" / "artifacts"
    if not esp.is_file():
        print(f"boot-test: no ESP image at {esp}; build the 'esp' target")
        return 1
    logs.mkdir(parents=True, exist_ok=True)

    failed = 0
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        cases = [
            ("debug", lambda log: debug_case(esp, log)),
            ("normal", lambda log: marker_case(
                esp, log, "desktop is under development")),
            ("missing-kernel",
             lambda log: missing_kernel_case(esp, log, work)),
        ]
        for name, application, marker in (
                ("installer", artifacts / "installer" / "INSTALL.EFI",
                 "ORIXIN OS Installer"),
                ("efi-app", artifacts / "tests" / "efi" / "TEST.EFI",
                 "Hello from ORIXIN TEST.EFI")):
            if application.is_file():
                image = replaced_loader(esp, application, work)
                cases.append((name, lambda log, i=image, m=marker:
                              marker_case(i, log, m)))
            else:
                print(f"SKIP  {name}: {application} not built")

        for name, case in cases:
            problems = case(logs / f"{name}.log")
            print(f"{'FAIL' if problems else 'PASS'}  {name}", flush=True)
            for problem in problems:
                print(f"      {problem}")
            failed += bool(problems)

    print(f"boot-test: {failed} case(s) failed; serial logs in {logs}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
