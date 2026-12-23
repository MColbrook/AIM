# AIM 322 · Global attraction for Wright-type delay equations

Kaiwen Jin · [yui.ui.siki@gmail.com](mailto:yui.ui.siki@gmail.com)

This package proposes a complete resolution of AIM 322. It proves convergence to zero for every continuous history in the stated feedback class and for every strict slope $`0<-f'(0)<\pi/2`$. The proof combines analytic sign-excursion estimates with exact arithmetic over normalized amplitude intervals. [Frozen AIM 322 statement](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/322-generalized-wright-global-attraction.md)

- [Manuscript](paper/manuscript.pdf) and [LaTeX source](paper/manuscript.tex)
- [Comparison with the exact target](TARGET_COMPARISON.md)
- [Verifier and inputs](code/) and [replay output](code/reproduction.json)
- [File hashes](SHA256SUMS.txt)

## Reproduction

The verification uses Python 3.13.3 and NumPy 2.4.4. Run these commands from the `code` directory in a local Python environment.

```sh
python3 -m pip install -r requirements.txt
python3 -B verify_aim322_certificate.py
```

The verifier replays the full outer cover and certifies the uniform small-depth bounds. It uses integers, rational arithmetic and outward-rounded intervals. The proof in the paper explains the transfer of those bounds to complete limit trajectories. The options `--part local`, `--part outer-low` and `--part outer-high` run individual components.

Build the paper with a standard TeX Live installation from the `paper` directory.

```sh
latexmk -pdf -halt-on-error manuscript.tex
```

OpenAI Codex assisted with the proof, verifier and manuscript. Two AI review passes on a frozen draft informed the clarity revisions. This package is a solution claim for mathematical review.
