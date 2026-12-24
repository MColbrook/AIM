# Hexagonal optimality of the Gaussian Gabor frame condition number

For every real density greater than one, the hexagonal lattice minimizes the ratio of the optimal Gaussian Gabor frame bounds among all full-rank planar lattices of that density. The proof gives strict inequality for every other lattice shape.

- [Paper (PDF)](paper/main.pdf)
- [LaTeX source](paper/main.tex), [proof body](paper/body.tex), [references](paper/references.bib)
- [Concordance with AIM 449](TARGET_COMPARISON.md)
- [Reproduction inputs](code/inputs.json) and [certificate driver](code/reproduce.py)

The proof uses a uniform comparison near density one, outward interval calculations over closed real-density cells, and an analytic high-density bound. The code recomputes the signs in the compact ranges from the exact rational inputs. The spectral and shape arguments that make those signs sufficient are in the paper.

## Reproduction

From this directory, with Python 3.13 available:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r code/requirements.txt
.venv/bin/python -B code/reproduce.py
```

The default command runs five checks, including the critical local and exterior strips, a near-critical transport cell, the initial Hessian bridge cells, and the high-density constants. For the full computation:

```sh
.venv/bin/python -B code/reproduce.py --all --jobs 4
```

The full computation ends with `"closed_real_cells": 2210` and `"full_cover": true`. Each job runs single-threaded, and `--jobs` controls the number of jobs active at once. Use `--list` to see run names and `--run NAME` to replay selected bands. Leave Python assertions enabled. The largest runs build reference sections with several hundred rows and can take appreciable time.

NumPy and SciPy propose trial vectors and spectral shifts. The certificate code uses outward fixed-point operations or exact integers and rationals for the acceptance signs. The floating-point proposal routines need not produce the same witnesses on different platforms, and a failed proposal cannot give a positive verdict.

Build the PDF from `paper/` with `latexmk -pdf -bibtex -interaction=nonstopmode -halt-on-error main.tex`. The checked build uses TeX Live 2025.

The paper's author is Kaiwen Jin. The manuscript discloses the role of OpenAI Codex in the development of the proof, the certificate code, and manuscript feedback.

## Review

A same-author AI audit covered the full argument and its certificate inputs. A separate AI reader and AI referee received the same frozen manuscript in fresh contexts, with each report withheld from the other evaluator. The referee recommended minor revision and reproduced representative critical-strip and real-density checks. The evaluations used the same host, with physical filesystem separation unverified. The revised manuscript clarifies the signed critical symbol, the spectral phase symmetry, the exact density joins, and the primary-source locators. The catalogue records a solution claim for external review.

[Full portable replay summary](FULL_REPLAY.json).
