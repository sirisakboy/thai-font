# Font catalog

[`fonts.csv`](fonts.csv) has one row per bundled TTF under `fonts/` and `needs-review/`. Paths are relative to the repository root.

| Column | Meaning |
|---|---|
| `path`, `filename` | Repository path and original basename |
| `family`, `style`, `full_name`, `postscript_name` | Names read from the font's name table |
| `copyright`, `license_text`, `license_url` | Embedded name-table metadata; not independently verified |
| `unicode_codepoints`, `has_unicode_thai` | Best Unicode cmap size and Thai-range mapping (`yes`, `no`, or `unknown`) |
| `sha256`, `size_bytes` | File integrity and uncompressed size |
| `folder_status` | `fonts` when under `fonts/`; `needs-review` when under `needs-review/` |
| `parse_status`, `parse_error` | FontTools full-table parse result and first reported error |

A `no` or `unknown` Thai mapping does not rule out legacy-encoded Thai glyphs. An empty license field is not evidence of permission. Name-table strings are untrusted font metadata; when importing the CSV into spreadsheet software, import the fields as plain text. See [`LICENSES.md`](../LICENSES.md) and the [audit notes](../docs/FONT_AUDIT.md).

Regenerate the catalog with Python 3.10+:

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/build_font_catalog.py
```
