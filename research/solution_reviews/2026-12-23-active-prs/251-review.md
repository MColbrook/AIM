# AIM 021 and pull request 251

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/251/commits/9ed4f1cee03c4e7fd5e9f761896d48b88692d4b5) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/021-robin-ppw.md). [Submitted proof](../../solutions/021-robin-ppw/paper/main.pdf).

**Decision** — Solved. There are smooth convex counterexamples to the universal same-volume Robin ratio inequality in every sufficiently large dimension, with the same positive Robin parameter on each domain and its comparison ball.

The stretched-domain volume asymptotic gives the first correction to the comparison ball radius. Factoring out the radial exponential gives the nonnegative transformed form with the residual term on the curved boundary and a growing Robin penalty on the side faces. The bounded energy argument forces radial constancy and zero side trace in the limit, and the weighted potential controls mass in the radial tail. Min–max gives the oscillator limit in both angular sectors.

The first angular sector provides the lower gap correction on the domain after removing its angular energy. The radial ball ground state gives a matching upper gap estimate with a first-moment bound for the trial cutoff. The distant Dirichlet faces give a growing oscillator barrier while their Gaussian volume loss tends to zero. The frequency modulation fixes the transverse second moment, and the residual estimate separates the singly odd sector above the required gap.

The combination of the leading terms is nonnegative by the convexity calculation, leaving the strictly positive length contribution. Fixing the auxiliary domain before taking the dimension large avoids any interchange of the two limits. The radial polynomial smoothing gives uniformly bi-Lipschitz pullbacks, convergence of the Robin surface terms and preservation of the strict gap at fixed boundary parameter.

This is the universal positive-parameter convex assertion in [Laugesen’s Conjecture G](https://arxiv.org/abs/1905.07658). The result for large positive planar parameters is a separate dimension-specific theorem. [Gao, Wang and Zhu](https://arxiv.org/abs/2612.22316).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
