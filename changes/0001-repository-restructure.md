# 0001: repository restructure

## Issue and approval
Requested directly by the maintainer, Parav Sharma. There is no issue number;
0001 starts the sequence.

## What was built
- **Layout:** every component has its own directory with a `README.md` and a
  `CHANGELOG.md`; the root changelog indexes them. No top-level `src/`.
- **Build:** one `CMakeLists.txt` per module instead of one file listing every
  source.
- **Names:** "Lemon" is now the display protocol (magic `ODSP`), `o-installer`
  is `installer` (`INSTALL.EFI`), `console_headLine` is `console_draw_heading`,
  `boot_tunables&types.h` is `boot_tunables.h`.
- **Licensing:** the Inter-derived font header declares OFL-1.1, with a
  `licenses/` folder beside the loader; `NOTICE` and a licensing guide replace
  `COPYING`. The project license is unchanged (Apache-2.0).
- **Process:** workflow, branch and patch, testing, review, release and
  licensing guides; issue and pull request templates; CI.
- **Removed:** duplicate, stale and textbook documents, the empty `o-gui/`,
  three empty Rust crates and the `.sh`/`.cmd` wrappers. All remain in history.

## What the tests check
- `tools/quality/tests/test_checks.py`: the structure and contribution checks
  accept a good tree and reject missing records, changelogs, tests, sign-offs,
  headers and links.
- `kernel/mm/tests/unit/test_buddy.c`: region alignment, address limits, partial
  pages and double registration.
- `kernel/lib/tests/unit/test_format.c`: conversions, width and truncation.
- `tests/integration/src/boot_test.py`: debug boot reaches "READY to launch" with
  no error lines; normal boot, installer and test application start.

## Test results
Ubuntu 24.04 sandbox, GCC 13.3, QEMU 8.2 with OVMF, rustc 1.91 with
`RUSTC_BOOTSTRAP=1` (not a rustup nightly).

- `run_tests.py` from a fresh clone: every step passed.
- Against a clean boot of the old tree, the kernel's INFO, WARN and ERROR lines
  match except the renamed display line. Lines that vary between boots (clock,
  memory-map counts) were left out; both trees manage 51938 pages.
- Planted bugs were caught: a wrong display magic failed the boot test, and
  removing the allocator's overlap guard failed its unit test.
- Before this change the boot menu host tests did not link. They pass now.

## What works well
The source moved with very few edits, the image builds with no new warnings, and
it boots to the same state. File moves are in their own commit, so
`git log --follow` works.

## Limitations and gaps
- Unit tests exist only for allocator set-up, the formatter, and the boot menu
  and boot information. None for the ELF loader, drivers, logging, console,
  shell, architecture code or panic path.
- The xHCI driver is not exercised by any test.
- The linker still warns about an executable stack (it did before).
- The contribution check proves a test file changed, not that it is a good test.
- The boot test relies on key timing with retries.
- ISO and USB media do not include license notices.
- Moved design notes were not re-verified line by line.
- This change is far above the normal size limit. It is a one-off; merge it with
  "Rebase and merge" so the move commit survives.

## Not tested
Real hardware; native Windows, WSL2 and Arch; a rustup nightly; the GitHub
Actions workflow; the `debug` and `efi-test-run` targets; chain-loading through
the menu; the installer's manual launchers; booting the ISO; writing a USB drive.

## AI assistance
Claude (Anthropic) did the whole change: the moves, renames, build files, checks,
tests and documentation. It needs a maintainer's review before merging.
