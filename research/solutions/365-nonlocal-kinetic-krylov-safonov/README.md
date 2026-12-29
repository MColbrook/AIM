# AIM 365 — A counterexample to Silvestre’s nonlocal kinetic Krylov–Safonov conjecture

**Solution claimed** pending independent verification.

[AIM 365 at revision b2ec0fac559f532fc0ed04fce81deea0ce07c68b](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/365-fractional-kinetic-krylov-safonov.md) asks whether comparability to a stable kernel and evenness in the velocity increment imply a uniform interior Hölder estimate. The answer claimed here is negative, disproving Silvestre’s nonlocal kinetic Krylov–Safonov conjecture (Conjecture 8.2).

The [Paper](https://yuiyuiui.github.io/AI4MResearch/papers/nonlocal-kinetic-krylov-safonov/) constructs bounded classical solutions in dimension $10^{18}$ with $s=1/200$, a fixed pair of positive ellipticity bounds and uniformly bounded forcing. The kernels are even in the increment. At time $3/4$, interior points with the same velocity and vanishing spatial separation have solution values differing by at least $1/2$. This refutes the general estimate and leaves low dimensions open in this argument.

OpenAI Codex developed the argument, drafted the manuscript and checked the mathematical details.

## Keywords

Kinetic transport, nondivergence form, nonlocal velocity diffusion, Krylov–Safonov, Hölder regularity, jump kernels.

The AI4MResearch release is at commit `fe6faf94eea05b0c4992a7183b451cee563131b3`.
