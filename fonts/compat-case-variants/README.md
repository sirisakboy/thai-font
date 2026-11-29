# Case-only filename variants

These 57 lower-case filename variants (all TrueType files) have the same SHA-256 contents as upper-case filenames in the parent `fonts/` directory. They are kept for compatibility with existing filename references, but stored separately so the repository can be checked out on case-insensitive filesystems.

The Windows installer skips this folder because the same font contents already exist under the other names. See [`docs/FONT_AUDIT.md`](../../docs/FONT_AUDIT.md) for the one non-identical `CHESS.TTF` / `chess.ttf` conflict; the lower-case `chess.ttf` is separately held in `needs-review/` and is not installed automatically.
