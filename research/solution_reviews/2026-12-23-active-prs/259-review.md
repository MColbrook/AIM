# AIM 012 and pull request 259

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/259/commits/3a0a78ac9d952c88ced940eaadbd8320d3ad20ac) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/012-sharp-pleijel-constant.md). [Submitted proof](../../012-sharp-pleijel-constant/main.pdf).

**Decision** — Solved. The nodal-domain-to-index limit superior is at most 2/π for every stated domain and real Dirichlet eigenbasis, and this constant is sharp.

Exponential tilting gives a preimage of almost every slope at a strict Jacobian-positive maximum in each compactly contained nodal domain. The weighted area formula yields the contribution 2π². The signed Jacobian is a cofactor divergence, and completing the square against the second field controls the positive part. The two fields extend through regular nodal arcs, and the inner-circle flux at each singular zero has the sign needed for the upper estimate.

The differential identity was checked by differentiating the normalized jets and retaining the derivatives of the normalization. Exact rational-function arithmetic checked the four vanishing terms, the remaining quadratic coefficient, the three coefficient identities used in the square estimate, and the integral identity for the weight. The submitted rational interval script replayed both stages and certified strictly positive lower bounds for the required signs and the five grouped final coefficients.

The interior spectral inequality applies since the regular one-sided boundary tangents give the lower C¹ condition and hence local star-shapedness. Holomorphic line estimates and two transverse centers control nodal length and total angular variation away from the boundary. The local flux cost is lower order after rescaling, and the crossing-domain count and the Faber–Krahn area bound control the boundary collar. Weyl’s law with multiplicities gives the stated basis-independent bound. The separated square sequence gives sharpness.

[Exact cancellation replay](259-cancellations.py) · [Submitted sign certificate](../../012-sharp-pleijel-constant/check.py) · [Spectral inequality and boundary criterion](https://arxiv.org/abs/1202.4876).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
