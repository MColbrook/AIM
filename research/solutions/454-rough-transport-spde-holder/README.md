# Hölder continuity for parabolic SPDEs with merely bounded transport noise

Kaiwen Jin's note gives a full-target solution claim for [AIM Problem 454](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/454-rough-transport-spde-holder.md). The proof is analytic.

- [Manuscript PDF](aim454.pdf)
- [Editable LaTeX source](aim454.tex)
- [Target comparison](TARGET_COMPARISON.md)
- [File manifest](PUBLIC_MANIFEST.json) and [checksums](SHA256SUMS)

The source is self-contained. With a TeX distribution including `amsart`, `latexmk` and `pdflatex`, build from this directory:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build aim454.tex
```

The paper records the use of OpenAI Codex in developing the proof, checking steps and preparing the manuscript. Independent mathematical review is requested.
