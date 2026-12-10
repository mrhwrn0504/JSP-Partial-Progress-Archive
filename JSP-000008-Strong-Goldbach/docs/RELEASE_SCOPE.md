# Release scope and file selection

This archive publishes the authored Strong Goldbach dossier and reproducibility materials from the supplied workspace.

## Included

- The 11 canonical files from the initial dossier (`00`–`10`) and their original SHA-256 manifest.
- The canonical research record `11`, all continuation notes `12`–`18`, and the December 9 Möbius matrix experiment script.
- The standalone Lean auxiliary file in `lean/`.

## Excluded as redundant or non-authored material

- The top-level copies of `00.md`–`10.md`: byte-identical duplicates of the included files in `docs/initial-dossier/`.
- The `11` recovery/reconstruction copies and temporary `.goldbach-recovery-patches/` directory: editing/recovery artifacts, not separate mathematical results. The canonical `11_研究推进_2026-12-02.md` is included.
- `Gold-44_external_reference.pdf`: a third-party reference paper, not an authored result. Its citation remains in the literature index; the paper itself is not redistributed.
- The separate 297-module Lean project is linked in `SOURCE_PROJECT.md`, not copied. Its GitHub owner is a different account and its repository declares no license; the archive owner confirmed redistribution rights are absent or uncertain.

This selection preserves the authored mathematical notes, computational experiment, and the standalone Lean supplement while avoiding duplicate recovery artifacts and unlicensed third-party files.
