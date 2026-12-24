# AIM 354 and pull request 190

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/190/commits/ac2ededd299278b14b8ada947e6dfdcd77d6f2ca) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/354-voltage-conductance-periodic.md). [Submitted proof](../../solutions/354-voltage-conductance-periodic/paper/main.pdf).

**Decision** — Solved. The submission constructs a nonnegative periodic solution of the full frozen model, with positive physical parameters and a nonzero first harmonic of the firing rate.

The weighted forward and backward estimates give the completed divergence resolvent and the outgoing trace. The weak Green identity retains the inhomogeneous reflecting-floor flux. The identification with the reset process treats grazing and the floor separately, so the firing trace is the cycle count used in the return operator.

The bounded conductance clock estimates give operator-norm convergence of the killed return, with the weighted tails removed in the proper order. The first phase corrector gives strictly positive feedback gain and negative noise damping. The projected return root is simple and matches the full firing-response multiplier including the diffusion term.

For each higher harmonic the small-noise leading term excludes an identically resonant branch. Analytic selection avoids all those zero sets and retains a nonzero crossing derivative. The complementary periodic equation is invertible on the same Sobolev space because the high-frequency response tends to zero. The two physical parameter columns are independent, so time-translation symmetry reduces the final equations to an analytic branch with nonzero first harmonic.

The corresponding prescribed period map contracts mass-zero differences. Its normalized fixed point is nonnegative and coincides with the signed periodic response. The reconstructed mean and noise parameters are positive, and the exponential weighted bound gives the required entropy, moments, continuity and vanishing weak flux at infinity.

The prescribed linear evolution and frozen gap were checked against Theorems 2.2 and 1.2 of [Fonte Sánchez and Mischler](https://arxiv.org/pdf/2408.02471).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
