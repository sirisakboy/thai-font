# Font collection audit

**Snapshot:** 2026-11-24<br>
**Method:** FontTools 4.68.0; opened every tracked TTF, read its name and best Unicode cmap, and attempted to parse every table. This is a structural parser check, not a test of visual quality, operating-system compatibility, or legal permission.

## Results

| Finding | Count | Treatment |
|---|---:|---|
| TTF files in the repository | 3,015 | Preserved; no font binary was edited |
| Total uncompressed TTF size | 244,223,257 bytes (about 244 MB) | The checkout also contains Git history and project files |
| Full-table parses with no reported error | 2,959 | Stored under `fonts/`; included by the Linux installer |
| Files with a FontTools parse error | 56 | Preserved under `needs-review/`; excluded by both installers |
| Files whose Unicode cmap contains Thai-range code points | 634 | Metadata indicator only; not a complete Thai-font classification |
| Exact byte-identical duplicate groups | 86 groups / 172 files | Kept to preserve original filenames; SHA-256 is in the catalog |

The FontTools errors were first reported in these tables:

| Table | Files | Reported issue |
|---|---:|---|
| `glyf` | 44 | Not enough glyph table data |
| `gasp` | 7 | More table data than the parser expected |
| `VDMX` | 2 | FontTools could not decode a `startsz` field |
| `LTSH` | 1 | Unknown table version |
| `cmap` | 2 | Truncated subtable data |

The parser findings are grounds for review, not a claim that every flagged font fails on every system. All 56 files remain available in `needs-review/`; only files under `fonts/` are installed automatically. The two truncated-`cmap` files are `needs-review/1.0tuswave_ps.ttf` and `needs-review/BEACHEXB.TTF`.

## Cross-platform filename review

The original flat directory contained 58 pairs of filenames that differed only by letter case. This would make checkouts ambiguous on Windows and case-insensitive macOS volumes. All 58 conflicts were separated into different directories, so there are now **zero case-insensitive path collisions** in the tracked files.

- 57 lower-case files are byte-identical to their upper-case counterparts. They are kept in `fonts/compat-case-variants/` for filename compatibility. The Windows installer skips these redundant copies to avoid overwriting the same destination filename.
- The remaining pair, `fonts/CHESS.TTF` and `needs-review/compat-case-variants/chess.ttf`, contains different bytes. The lower-case file was separately flagged by the `VDMX` parse and is not installed by default.

The catalog also exposes exact duplicate content by SHA-256; no binaries were deleted during organization.

## Unicode coverage caveat

`has_unicode_thai=yes` means a readable Unicode cmap maps at least one code point in U+0E00–U+0E7F. A `no` or `unknown` value does not prove that a font cannot render Thai: older fonts may rely on legacy encodings, and a cmap may be absent or unreadable. Conversely, a Unicode mapping alone does not guarantee correct shaping or good glyph coverage. Test the font with the scripts and platforms your project supports.

## Reproduce the catalog

From the repository root, with Python 3.10+:

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/build_font_catalog.py
```

The generated [`catalog/fonts.csv`](../catalog/fonts.csv) includes relative path, embedded names and license metadata, Unicode cmap coverage, file size, SHA-256, collection status, and any parser error. Embedded license strings are unverified; see [`LICENSES.md`](../LICENSES.md) before using or redistributing a font.
