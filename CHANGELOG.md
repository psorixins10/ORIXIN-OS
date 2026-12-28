# Changelog

The index of changes. Each entry links the changelog of every component it
touched; the details are there. Older history:
[before the restructure](docs/history/changelog-before-restructure.md).

## Unreleased

### 0001: repository restructure ([record](changes/0001-repository-restructure.md))

Every component moved into its own directory, informal names replaced, tests,
checks and a contribution process added. `COPYING` replaced by `NOTICE` and the
licensing guide; `o-gui/` and helper wrapper scripts removed.

- [boot/protocol](boot/protocol/CHANGELOG.md)
- [boot/uefi-api](boot/uefi-api/CHANGELOG.md)
- [boot/uefi-loader](boot/uefi-loader/CHANGELOG.md)
- [installer](installer/CHANGELOG.md)
- [kernel](kernel/CHANGELOG.md)
- [kernel/arch/x86_64](kernel/arch/x86_64/CHANGELOG.md)
- [kernel/core](kernel/core/CHANGELOG.md)
- [kernel/lib](kernel/lib/CHANGELOG.md)
- [kernel/log](kernel/log/CHANGELOG.md)
- [kernel/console](kernel/console/CHANGELOG.md)
- [kernel/shell](kernel/shell/CHANGELOG.md)
- [kernel/mm](kernel/mm/CHANGELOG.md)
- [drivers/serial](drivers/serial/CHANGELOG.md)
- [drivers/pic](drivers/pic/CHANGELOG.md)
- [drivers/pit](drivers/pit/CHANGELOG.md)
- [drivers/ps2](drivers/ps2/CHANGELOG.md)
- [drivers/xhci](drivers/xhci/CHANGELOG.md)
- [display](display/CHANGELOG.md)
- [tools/devtool](tools/devtool/CHANGELOG.md)
- [tools/quality](tools/quality/CHANGELOG.md)
- [tools/iso-builder](tools/iso-builder/CHANGELOG.md)
- [tools/usb-writer](tools/usb-writer/CHANGELOG.md)
- [tests/integration](tests/integration/CHANGELOG.md)
- [cmake](cmake/CHANGELOG.md)
- [docs](docs/CHANGELOG.md)
- [Readme](README.md) "Adding ORIXIN OS Intro"
- [Readme](README.md) "Adding ORIXIN OS QEMU Boot Preview"