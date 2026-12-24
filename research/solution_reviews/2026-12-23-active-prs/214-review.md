# AIM 449 and pull request 214

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/214/commits/6fe1ad24028b12c60caa389d865bd648cb645f94) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/449-gaussian-gabor-hexagonal-optimality.md). [Submitted proof](../../solutions/449-gaussian-gabor-hexagonal-optimality/paper/main.pdf).

**Decision** — Partially resolved. The audit verifies hexagonal optimality for every shape on $`1<\delta\le201/200`$ and $`\delta\ge29\sqrt3/(8\pi)`$. The intermediate real-density certificate remains under verification.

The normalized Weyl representation preserves the exact two frame bounds up to the common density factor. Fiber translation recovers all phases at real densities. The coherent-state representation, critical Zak zero and Bargmann disk localization give the lower reference comparison needed even as the density tends to one.

For the critical strip the proof uses separate local and exterior witnesses. The complete near-critical runs reported one local entry and two exterior entries. The exact normalized maximum is controlled by the hexagonal-torus Green identity, and the transport and shape estimates keep the gain proportional to the square of the deformation radius.

For the high-density range the shortest-vector test bounds the reduced height of any competing shape. Rotation averaging gives the first-shell gain, and the higher-shell change is controlled relative to that gain. The independent rational replay verified $`P_{\rm min}>1/10`$, normalized tail change below $`197/1000`$ and reference tail below $`1/200`$. The two reference spectral edge sequences yield the requisite strict directions.

The intermediate method uses contiguous closed rational density cells, exact finite-section signs and covered shape boxes. The full replay of those cells remains incomplete. The verified ranges above support the partial entry.

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
