# Needs review before use

These 56 font files are preserved in the repository, but FontTools 4.68.0 reported an error while parsing one or more of their tables. The Linux and Windows installers intentionally exclude this directory.

A parser error is a reason to review and test a file, not proof that it cannot render on every platform. The error and embedded metadata for each file are recorded in [`catalog/fonts.csv`](../catalog/fonts.csv); the audit method and error counts are in [`docs/FONT_AUDIT.md`](../docs/FONT_AUDIT.md).

Do not move a file back into `fonts/` until it has been checked on supported systems and its redistribution rights are clear. The case-conflicting [`chess.ttf`](compat-case-variants/chess.ttf) is stored separately; the different `CHESS.TTF` file remains in `fonts/`.
