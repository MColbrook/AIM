# AIM 453 and pull request 204

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/204/commits/3cfefedf47b1da0a0a6680e2c8f7fbdeee935a1c) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/453-bourgain-spencer-nonperturbative-homogenization.md). [Submitted proof](../../solutions/453-bourgain-spencer-nonperturbative-homogenization/paper.pdf).

**Decision** — Solved. The manuscript gives one law-dependent collection of tensors for all smooth compactly supported forcings and all tolerances in the frozen finite-contrast target.

The cell-average Schur decomposition preserves the original weak equation. The triangular-hat right inverse gives a coercive extension on all edge fields, with locality from the zero-cell-mean energy estimate. Affine gradient and flux tests yield homogenization of the constrained fine problems at each fixed offset.

The sparse mask uses independent color classes of bounded noise neighborhoods and leaves the averaged distant pairing unchanged to arbitrary algebraic accuracy. The coercive short inverse remains bounded after the long part is removed. Weighted long links have small block operator norms by the density cap.

The separated-cut cancellation applies to the actual conditioned fields, including the incident weights and localized short inverse. The chain estimate uses phase coefficients to impose the missing-pair exclusions and extracts two long links. The two chosen coincidences connect the three remaining intervals as a tree, giving the claimed summable block bound.

The continuum scalar response uses the two adjoint lifts and the fine inverse in the lowest Bloch mode. The multiplier expansion has a positive quadratic term, and uniqueness of the homogeneous jets fixes the tensors across scales and tolerances. Taking the finite reciprocal series gives the exact signed recursion and Plancherel gives the whole-space error.

The affine test inputs were checked against Propositions 1.7 and 1.10 of [Armstrong, Kuusi and Mourrat](https://perso.ens-lyon.fr/jean-christophe.mourrat/AKMbook.pdf).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
