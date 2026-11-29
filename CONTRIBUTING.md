# Contributing

Thank you for helping make this collection easier to search, safer to use, and useful to developers around the world.

## Before adding a font

- Include a reliable source URL and the author's or distributor's name where known.
- Confirm that redistribution in this repository is permitted. A copyright notice or an embedded `license_text` alone is not sufficient proof.
- Preserve the original license and attribution notices. Do not submit fonts whose redistribution terms are unknown or prohibit redistribution.
- Prefer original filenames. If a filename differs from another only by letter case, place the lower-case variant in `fonts/compat-case-variants/` (or its matching `needs-review/` folder) so Windows and case-insensitive macOS checkouts remain conflict-free.
- Put fonts that fail the full-table FontTools parse in `needs-review/`; do not overwrite or repair the binary without a documented source and review.

## Regenerate the inventory

The catalog is generated from font metadata and file hashes. It does not determine legal rights.

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/build_font_catalog.py
```

Review `catalog/fonts.csv` and `docs/FONT_AUDIT.md` after adding, removing, or moving fonts. Keep all paths relative to the repository and use forward slashes in documentation.

## Checks before opening a pull request

```bash
bash -n install-linux.sh
git diff --check
```

If you change the Windows batch file, also test it from a directory other than the repository and with filenames containing spaces or `!`. The installer must not overwrite existing files in a user's Fonts folder.

Please explain the source, license evidence, and any catalog or audit changes in your pull request. Do not add generated previews, archives, or unrelated font collections.
