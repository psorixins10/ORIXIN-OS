#!/usr/bin/env sh
# SPDX-License-Identifier: Apache-2.0
#
# Builds and runs the host-side boot menu and boot information tests.
# Needs a host gcc and, for PNG output, python3 with Pillow.
#
set -eu

HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(CDPATH= cd -- "$HERE/../../../.." && pwd)
LOADER=$ROOT/boot/uefi-loader
OUT=${OUT:-$HERE/out}
mkdir -p "$OUT"

CFLAGS="-std=gnu11 -fshort-wchar -Wall -Wextra -Wno-unused-parameter \
  -DEFIAPI= -I$ROOT/boot/protocol/include -I$ROOT/boot/uefi-api/include -I$LOADER/include"

# Boot information: checks every field BootInfoCreate() fills.
gcc $CFLAGS "$HERE/boot_info_test.c" "$LOADER/src/boot/boot_info.c" -o "$OUT/boot_info_test"
"$OUT/boot_info_test"

# Entry point: what efi_main does when the boot flow fails.
gcc $CFLAGS "$HERE/efi_main_test.c" "$LOADER/src/main.c" -o "$OUT/efi_main_test"
"$OUT/efi_main_test"

# Boot menu: ORIXIN_UI_HOST_TEST swaps the TSC clock for the fake one.
gcc -O2 $CFLAGS -DORIXIN_UI_HOST_TEST "$HERE/menu_host.c" \
  "$LOADER/src/boot/boot_menu.c" "$LOADER/src/boot/ui/ui_graphics.c" \
  "$LOADER/src/graphics/graphics.c" \
  -o "$OUT/menu_host"

# usage: menu_host <scenario> [width height pixel_format extra_entries]
export OUT
"$OUT/menu_host" intro  1920 1080 1 3
"$OUT/menu_host" nav    1920 1080 1 3
"$OUT/menu_host" debug  1920 1080 1 3
"$OUT/menu_host" nav    1280  720 0 2

if python3 -c "import PIL" 2>/dev/null; then
    python3 - "$OUT" <<'PY'
import glob, sys
from PIL import Image
for f in glob.glob(sys.argv[1] + "/*.ppm"):
    Image.open(f).save(f[:-4] + ".png")
PY
fi
echo "screenshots: $OUT"
