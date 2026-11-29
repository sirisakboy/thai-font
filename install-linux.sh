#!/usr/bin/env bash
# SPDX-License-Identifier: CC0-1.0
# Install the collection for the current Linux user (no sudo required).
# Fonts under needs-review/ are deliberately excluded.
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
FONT_SOURCE_DIR="$SCRIPT_DIR/fonts"
FONT_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/fonts/thai-font"

if [[ ! -d "$FONT_SOURCE_DIR" ]]; then
    echo "Error: font directory not found: $FONT_SOURCE_DIR" >&2
    exit 1
fi

mkdir -p -- "$FONT_DIR"
echo "Source: $FONT_SOURCE_DIR"
echo "Target: $FONT_DIR"
echo "Notice: this copies all reviewed fonts; confirm each font's license before use."

count=0
while IFS= read -r -d '' font_file; do
    cp -f -- "$font_file" "$FONT_DIR/"
    count=$((count + 1))
done < <(find "$FONT_SOURCE_DIR" -type f -iname '*.ttf' -print0)

if (( count == 0 )); then
    echo "Error: no .ttf files found in $FONT_SOURCE_DIR" >&2
    exit 1
fi

echo "Copied $count font files."
if command -v fc-cache >/dev/null 2>&1; then
    echo "Refreshing the font cache..."
    fc-cache -f "$FONT_DIR" >/dev/null
    echo "Done. Restart open applications if the fonts do not appear."
else
    echo "Warning: fc-cache is not installed; install fontconfig to refresh the cache." >&2
fi

echo 'Example: fc-match "Sarabun"'
