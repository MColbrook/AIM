# AIM 424 — The sharp magnetic Berezin–Li–Yau inequality for varying fields in the plane

[AIM 424, pinned statement](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/424-does-the-sharp-liyau-bound-hold-for-varying-magnetic-fields.md)

**Solution claimed** pending independent verification.

[Paper](https://yuiyuiui.github.io/AI4MResearch/papers/sharp-magnetic-berezin-li-yau/)

The paper proves the sharp magnetic Berezin–Li–Yau inequality for varying fields in the plane. For every bounded planar domain $\Omega$, every smooth real vector potential $A$ on a neighbourhood of its closure, and every integer $N\ge 1$, the first $N$ Dirichlet eigenvalues of $(-i\nabla+A)^2$, counted with multiplicity, have sum at least $2\pi N^2/|\Omega|$. This covers the full question at the linked revision. No boundary regularity or restriction on the sign or variation of the field is needed. The result concerns two dimensions.

The proof integrates a trace bound for two shifted Hermitian matrices and applies it to compressions of the magnetic momenta. By cutting off the potential for test functions supported away from the pole, we recover the Frank–Hansson conjecture for the Aharonov–Bohm operator, previously proved by Levitin, Polterovich and Speciel.

OpenAI Codex developed the argument, drafted the manuscript and checked the mathematics and exposition.

## Keywords

Magnetic Dirichlet Laplacian, varying magnetic field, Berezin–Li–Yau inequality, eigenvalue sums, Riesz means, Aharonov–Bohm operator.

The AI4MResearch release is at commit `81375da479a245aecb667a6f9328928681ca144a`.
