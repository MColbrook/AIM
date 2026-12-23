# AIM 428 and pull request 252

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/252/commits/b0af7d590078f01f0ab521018e875e574dd0f167) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/428-the-sharp-first-steklov-eigenvalue-with-fixed-boundary-area.md). [Submitted proof](../../solutions/428-first-steklov-fixed-area/main.pdf).

**Decision** — Solved. The submitted matched model gives the exact sharp fixed-boundary-area Steklov constant for each dimension n ≥ 3. Smooth connected perforated balls approach the value.

Subtracting the radial flux uses only the normal projection bound on every boundary component. The matched harmonic shell gives the constant radial identity and determines the total boundary-plus-interior mass. The algebraic root gives a model in dimensions n ≥ 7. Exact rational checks reproduced the matching sign and radius inequalities in dimensions three through six.

In the low dimensions, varying the initial angle slope at fixed amplitude supplies the missing boundary-mean parameter. The Jacobi comparison controls the first maximum and its size, and the radial integrand has a single change of sign with the cutoff on the required side of that maximum. Differentiating the positive-part integral therefore gives its maximum at the matched model. The centering argument cancels all boundary means while retaining that bound.

The ground-state identity makes the angular sectors nonnegative, and the radial sector has at most one negative direction by the Hardy estimate or the single zero of the height. This identifies the first positive frequency of the limit measure. The hole-reflection extension, scaled cube trace estimate and weak energy bound give the lower limit for bounded density truncations. Monotone truncation and fixed-area dilation complete sharpness.

The exact fixed-area question is in [Fraser and Schoen](https://arxiv.org/abs/1711.04381v1).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
