#!/usr/bin/env python3
# SPDX-License-Identifier: CC0-1.0
"""Build the searchable CSV inventory for the bundled TrueType fonts.

Requires FontTools (see requirements-dev.txt). The output contains data read
from each font's own name/cmap tables; it does not verify ownership or licensing.
"""
from __future__ import annotations

import csv
import hashlib
import logging
from pathlib import Path
from typing import Any

from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
FONT_ROOTS = (ROOT / "fonts", ROOT / "needs-review")
OUTPUT = ROOT / "catalog" / "fonts.csv"
COLUMNS = (
    "path",
    "filename",
    "family",
    "style",
    "full_name",
    "postscript_name",
    "copyright",
    "license_text",
    "license_url",
    "unicode_codepoints",
    "has_unicode_thai",
    "sha256",
    "size_bytes",
    "folder_status",
    "parse_status",
    "parse_error",
)


def _name_value(name_table: Any, preferred_ids: tuple[int, ...]) -> str:
    """Return a deterministic, human-readable name-table value."""
    for name_id in preferred_ids:
        records = [record for record in name_table.names if record.nameID == name_id]
        records.sort(
            key=lambda record: (
                record.langID not in (0x0409, 0),
                record.platformID not in (3, 0),
                getattr(record, "platEncID", 0) not in (10, 1, 0),
            )
        )
        for record in records:
            try:
                decoded = record.toUnicode().replace("\x00", " ")
                value = "\n".join(line.rstrip() for line in decoded.splitlines()).strip()
            except (UnicodeDecodeError, LookupError):
                continue
            if value:
                return value
    return ""


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as font_file:
        for chunk in iter(lambda: font_file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _font_row(path: Path) -> dict[str, str | int]:
    relative_path = path.relative_to(ROOT).as_posix()
    row: dict[str, str | int] = {
        "path": relative_path,
        "filename": path.name,
        "family": "",
        "style": "",
        "full_name": "",
        "postscript_name": "",
        "copyright": "",
        "license_text": "",
        "license_url": "",
        "unicode_codepoints": "",
        "has_unicode_thai": "unknown",
        "sha256": _sha256(path),
        "size_bytes": path.stat().st_size,
        "folder_status": "needs-review" if "needs-review" in path.parts else "fonts",
        "parse_status": "ok",
        "parse_error": "",
    }

    font: TTFont | None = None
    try:
        # Lazy loading lets us preserve useful names even when a different
        # table (for example, a truncated cmap) is malformed.
        font = TTFont(path, lazy=True, recalcBBoxes=False, recalcTimestamp=False)
        if "name" in font:
            names = font["name"]
            row["family"] = _name_value(names, (16, 1))
            row["style"] = _name_value(names, (17, 2))
            row["full_name"] = _name_value(names, (4,))
            row["postscript_name"] = _name_value(names, (6,))
            row["copyright"] = _name_value(names, (0,))
            row["license_text"] = _name_value(names, (13,))
            row["license_url"] = _name_value(names, (14,))

        parse_error: Exception | None = None
        try:
            cmap = font.getBestCmap()
            if cmap is not None:
                row["unicode_codepoints"] = len(cmap)
                row["has_unicode_thai"] = (
                    "yes"
                    if any(0x0E00 <= codepoint <= 0x0E7F for codepoint in cmap)
                    else "no"
                )
        except Exception as error:
            # Keep cmap coverage useful even when a different table is broken.
            parse_error = error

        # Load every table so parse_status represents a full-table parse,
        # rather than only a successful read of the name and cmap tables.
        for table_tag in font.keys():
            try:
                font[table_tag]
            except Exception as error:
                if parse_error is None:
                    parse_error = error

        if parse_error is not None:
            raise parse_error
    except Exception as error:  # Keep malformed files in the inventory.
        row["parse_status"] = "error"
        row["parse_error"] = f"{type(error).__name__}: {error}"
    finally:
        if font is not None:
            font.close()

    return row


def main() -> int:
    # Suppress standard FontTools log warnings; parse exceptions are recorded
    # in the CSV so users can review them without losing a catalog row.
    logging.disable(logging.WARNING)

    font_paths = sorted(
        (
            path
            for font_root in FONT_ROOTS
            if font_root.is_dir()
            for path in font_root.rglob("*")
            if path.is_file() and path.suffix.lower() == ".ttf"
        ),
        key=lambda path: path.relative_to(ROOT).as_posix().casefold(),
    )
    if not font_paths:
        raise SystemExit("No .ttf files found under fonts/ or needs-review/.")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    rows = [_font_row(path) for path in font_paths]
    with OUTPUT.open("w", encoding="utf-8", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    errors = sum(row["parse_status"] == "error" for row in rows)
    thai_mapped = sum(row["has_unicode_thai"] == "yes" for row in rows)
    print(f"Wrote {len(rows)} font records to {OUTPUT.relative_to(ROOT)}.")
    print(f"Full-table parse errors: {errors}; Unicode Thai mappings detected: {thai_mapped}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
