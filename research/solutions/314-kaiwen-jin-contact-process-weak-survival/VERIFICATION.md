# Manuscript checks and review scope

The submission contains a complete analytic proof. Its [target comparison](TARGET_COMPARISON.md)
identifies the hypotheses, threshold definitions and cited mathematical inputs.

## AI use and review

OpenAI Codex developed the proof and assisted with writing. One Codex reader
session and one separate Codex mathematical referee session read the same
anonymous draft on 2026-12-03. The mathematical referee recommended minor
revision and reported no unresolved substantive step in that draft. The author
revised the exposition and corrected two theorem locators, then checked the
revised proof against the stated target. The reports were AI evaluations of the
pre-revision draft. Independent mathematical review of the submitted version
is requested.

## Reproduction

From this directory, with TeX Live 2025 and latexmk 4.86a, run

~~~sh
env SOURCE_DATE_EPOCH=1796260740 FORCE_SOURCE_DATE=1 \
  latexmk -pdf -interaction=nonstopmode -halt-on-error -no-shell-escape \
  -outdir=build paper/main.tex
shasum -a 256 -c SHA256SUMS
~~~

The isolated rebuild used the supplied LaTeX file and standard TeX packages.
All 16 pages matched the distributed PDF in extracted text and raster output.
Internal destinations and external link annotations also matched. The author
checked the rendered pages for equation, reference and layout errors.
`SHA256SUMS` verifies the distributed files.
