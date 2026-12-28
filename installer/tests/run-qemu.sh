#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
# Cross-platform implementation lives in run-qemu.py.
set -euo pipefail
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
exec python3 "$SCRIPT_DIR/run-qemu.py" "$@"
