# Licensing

The project is [Apache-2.0](../../LICENSE).

## Contributions

- You contribute under Apache-2.0 and keep the copyright of your work.
- Sign off every commit (`git commit -s`). It certifies the
  [Developer Certificate of Origin](https://developercertificate.org/): you have
  the right to submit the work under this license.
- Only a person signs off. An AI tool never adds a `Signed-off-by` line.

## Source files

Start each file with `SPDX-License-Identifier: <id>`. CI checks that it is there.

## Third-party material

1. Ask first, through an accepted issue.
2. Keep it in a component that has a `licenses/` folder next to its `src/`, with
   the license text and a `README.md` naming the covered files.
3. Mark the files with their own SPDX identifier and add them to `NOTICE`.
4. Permissive licenses (MIT, BSD, Apache-2.0, ISC; OFL for fonts) are acceptable.
   Copyleft code needs a maintainer decision before it is used.

Today only the boot loader contains third-party material:
[Inter font data](../../boot/uefi-loader/licenses/README.md).

## Open items

- The bitmap fonts `font8x8.h` and `font8x16.h` (in `kernel/console`) are marked
  Apache-2.0. A maintainer should confirm they are original work.
- The ISO and USB tools do not yet copy license notices onto the media.
