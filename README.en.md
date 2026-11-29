<h1 align="center">🇹🇭 Thai Font Collection</h1>

<p align="center">A Thai-focused TTF archive for typography, design, and software projects — with a searchable catalog and simple installers.</p>

<p align="center"><a href="README.md">อ่านเอกสารภาษาไทย</a> · <a href="LICENSES.md">Licensing</a></p>

<p align="center">
  <img alt="3,015 TTF files" src="https://img.shields.io/badge/TTF-3%2C015-8B3A3A?style=for-the-badge">
  <img alt="2,959 fonts passed the structural parse" src="https://img.shields.io/badge/structurally%20checked-2%2C959-236B55?style=for-the-badge">
  <img alt="Per-font licensing" src="https://img.shields.io/badge/font%20rights-per--font%20review-C18B2C?style=for-the-badge">
</p>

> **Please read before use:** The bundled fonts have different authors and terms. The collection is not covered by one CC0 license, and not every file maps Thai characters through Unicode. Verify rights and test the font you choose before using or redistributing it.

## Contents

- [About](#about)
- [Quick start](#quick-start)
- [Install](#install)
- [Find and use fonts in projects](#find-and-use-fonts-in-projects)
- [Repository layout](#repository-layout)
- [Licensing](#licensing)
- [Contributing](#contributing)
- [Sponsoring](#sponsoring)

## About

The repository contains **3,015 `.ttf` files** (about 244 MB uncompressed). Original filenames are preserved where possible to make searching and attribution easier. The collection includes Thai, Latin, decorative, and other-script typefaces; inspect the catalog and test character coverage before choosing a font.

- **2,959 files** are in `fonts/` and were read by FontTools without a reported table-parse error.
- **56 files** are kept in `needs-review/` because FontTools reported a parse error. They are preserved, but the installers do not install them automatically.
- A Unicode cmap with Thai-range mappings was detected in **634 files**. This does not include legacy-encoded Thai fonts and is not a rendering-quality guarantee.

See [`docs/FONT_AUDIT.md`](docs/FONT_AUDIT.md) for the method and limitations. Search family names, styles, metadata, hashes, and status in [`catalog/fonts.csv`](catalog/fonts.csv).

## Quick start

```bash
git clone https://github.com/sirisakboy/thai-font.git
cd thai-font
```

**This is a large collection.** The Linux script copies every file under `fonts/`; the Windows script skips 57 byte-identical case-only aliases and any same-name files already present. Neither installer selects Thai-only fonts or filters by license. Installing thousands of fonts may slow or clutter font menus in some apps. Review [`LICENSES.md`](LICENSES.md) and use only fonts whose terms permit your intended use.

## Install

### Linux — current user

```bash
chmod +x install-linux.sh
./install-linux.sh
```

The script recursively copies `fonts/` to `$XDG_DATA_HOME/fonts/thai-font` when `XDG_DATA_HOME` is set, or to `~/.local/share/fonts/thai-font` otherwise, then refreshes the cache with `fc-cache`. Restart open applications if the fonts do not appear. Check a match with:

```bash
fc-match "Sarabun"
```

To install only selected fonts, use the path from `catalog/fonts.csv` and quote filenames, including those with spaces or apostrophes. In an interactive Bash shell, escape `!` as `\!`; the installer handles these special filenames automatically:

```bash
FONT_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/fonts/thai-font"
mkdir -p "$FONT_DIR"
cp -- "fonts/Your Font.ttf" "$FONT_DIR/"
fc-cache -f "$FONT_DIR"
```

To uninstall, remove only the directory created by the script and refresh the cache:

```bash
rm -rf -- "${XDG_DATA_HOME:-$HOME/.local/share}/fonts/thai-font"
fc-cache -f
```

### Windows — current user

Double-click `install-windows.bat` or run it from Command Prompt. It copies reviewed fonts to `%LOCALAPPDATA%\Microsoft\Windows\Fonts`, does not overwrite existing same-name files, and skips byte-identical case-only aliases. If a font does not appear in Windows or an app, open **Settings → Personalization → Fonts** or install the selected file from the Fonts folder, then restart the app.

### macOS

Open **Font Book** and add only the `.ttf` files you selected and have permission to use. Avoid installing the whole collection unless you need it.

> The Linux and Windows scripts do not verify licenses or visual rendering, and they do not install files in `needs-review/`.

## Find and use fonts in projects

Search `catalog/fonts.csv` by family or filename. `has_unicode_thai` only reports whether the Unicode cmap maps at least one Thai-range code point. Some older Thai fonts use a legacy encoding; see the [font audit](docs/FONT_AUDIT.md) and [Thai rendering guide](docs/THAI_TEXT_RENDERING.md) for details.

Example CSS after copying a font **whose license permits web embedding** into your project assets:

```css
@font-face {
  font-family: "ThaiProject";
  src: url("./assets/fonts/YourLicensedFont.ttf") format("truetype");
  font-style: normal;
  font-weight: 400;
  font-display: swap;
}

body {
  font-family: "ThaiProject", "Noto Sans Thai", sans-serif;
}
```

Example Flutter configuration:

```yaml
flutter:
  fonts:
    - family: ThaiProject
      fonts:
        - asset: assets/fonts/YourLicensedFont.ttf
```

These are configuration examples only. Confirm embedding and redistribution rights, the actual filename, character coverage, and rendering on your target devices.

## Repository layout

```text
thai-font/
├── fonts/                         # 2,959 files that passed the structural parse
│   └── compat-case-variants/       # Case-only duplicates isolated for cross-platform checkouts
├── needs-review/                   # 56 flagged files; not installed automatically
├── catalog/fonts.csv               # Index generated from font metadata
├── docs/FONT_AUDIT.md              # Audit method and results
├── docs/THAI_TEXT_RENDERING.md      # Avoid clipping Thai marks
├── scripts/build_font_catalog.py   # Regenerates the CSV
├── install-linux.sh
├── install-windows.bat
├── SPONSORS.md                     # Draft sponsor template; no active payment channel
├── LICENSES.md
├── CONTRIBUTING.md
├── README.md
└── README.en.md
```

## Licensing

There is no single license for the bundled font files. Embedded metadata may be incomplete or unverified; an empty license field does not mean public domain. Read [`LICENSES.md`](LICENSES.md) before installing, embedding in an app or website, redistributing, or using a font commercially.

## Contributing

Contributions to the catalog, documentation, and source verification are welcome. Before adding a font, confirm that redistribution is permitted and provide reliable source information. See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Sponsoring

See [`SPONSORS.md`](SPONSORS.md) for the draft sponsorship template. No real sponsor, payment channel, amount, or contact details have been added yet.
