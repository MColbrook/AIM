# Comparison with AIM 156

[Original problem at revision b2ec0fac559f532fc0ed04fce81deea0ce07c68b](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/156-eikonal-entropy-concentration.md) · [Manuscript](paper/main.pdf)

| Original requirement | Manuscript location and coverage |
| --- | --- |
| Any open planar domain | Theorem 1, p. 2. Section 8, p. 12, passes from interior patches to the full open set by a countable cover. |
| Essentially bounded unit field and distributional divergence zero | Theorem 1, p. 2, assumes exactly these conditions. The stream potential on interior balls is derived in Section 1. |
| Full $`C^{1,1}(S^1;\mathbb R^2)`$ entropy class with tangent angular derivative | Section 1, p. 2, defines the prescribed class. The estimate (3) and Section 8 apply to every entropy in it. The corner fluxes in Section 2 are auxiliary and their joint production is constructed from the critical estimate. |
| Each entropy production is a locally finite signed Radon measure | Theorem 1, p. 2, has this premise. Critical local Besov control and the kinetic measure follow from Ghiraldin–Lamy, Theorem 2.6. |
| Approximate jump set defined by two distinct mean traces on opposite half-balls | The definition before Theorem 1, p. 2, uses these traces. Section 8, p. 12, verifies that the points carrying the final measure have those traces. |
| Every total variation vanishes off the approximate jump set | Theorem 1 states the full affirmative conclusion. Sections 4–7 put the relevant angular graph projections on countably many Lipschitz graphs. Identity (12) and the finite-length nullity (2) remove the off-jump kinetic marginal. Equation (3) transfers this to each entropy. |

## Cited inputs and the critical step

- Ghiraldin–Lamy, Theorem 2.6, supplies the critical Besov and kinetic formulations for finite entropy production. [Primary source](https://arxiv.org/abs/1802.01373v1)
- De Lellis–Otto, Theorem 1, gives the structural jump locus, the off-locus vanishing on sets of finite length and the vanishing mean oscillation used in Section 1. [Primary source](https://ems.press/journals/jems/articles/141)
- Marconi, Proposition 2.5, Corollary 3.4 and Lemmas 2.7, 3.1 and 3.5, identifies the minimal disintegration and gives the trajectory description used to obtain the approximate value off the structural jump locus. [Primary source](https://arxiv.org/abs/2104.07125v1)
- Lamy–Lorent–Peng, Lemma 5.1, provides the weighted cubic bound used to prove (3). Paolini–Stepanov, Proposition 3.8 and Theorem 5.1, provides cycle removal and arc decomposition for the cutoff normal currents in Section 5. [Weighted bound](https://arxiv.org/abs/2504.20933v1) · [Current decomposition](https://arxiv.org/abs/1303.5664v1)
- Lamy–Marconi, Theorem 1.1, covers the supercritical Besov range $`p<3`$. The manuscript explains how their odd-entropy theorem implies concentration for the full entropy class in that range. Sections 2–8 give the critical step under the original finite-entropy hypotheses. [Primary source](https://arxiv.org/abs/2509.16692v1)

## Review status

This is a complete solution claim with an analytic manuscript. A frozen draft received separate AI reader and mathematical referee reviews, followed by one revision. Independent mathematical review of the submitted argument is requested.
