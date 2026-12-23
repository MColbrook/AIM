# AIM 472 and pull request 220

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/220/commits/f68c8d9d3a9c140ad768f31e2ef850cf10b0e3cb) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/472-manifold-fractional-pme-weak-dual-uniqueness.md). [Submitted proof](../../solutions/472-manifold-fractional-pme-weak-dual-uniqueness/paper/main.pdf).

**Decision** — Solved. Every nonnegative weak dual solution in the stated class is unique for a given admissible datum, for all stated manifold, exponent and fractional-order parameters.

The Green-weight estimates and the potential identity yield a uniform bound on the time-dependent centered weighted norms from the datum alone. Averaging the potential equation over nested positive-time intervals and applying the uniformly local integrability bootstrap gives a bounded potential away from time zero.

The concave potential transform produces a positive nonlocal square term. The square term absorbs the cutoff error while the bounded potential controls the initial localized energy. Weighted resolvent averaging and lower semicontinuity then yield the positive-time local integrability of the power needed for comparison.

On a bounded domain, the killed form is coercive. Comparing implicit resolvent steps to the time-averaged equation with nonnegative exterior values gives the dual-energy bound on the flux approximation. The time mollifier and local trace allow comparison with each zero-exterior flow for a datum dominated by the given trace. The monotone exhaustion gives a common lower solution. Subtraction in the full potential identity and positivity show equality, and weighted continuity gives equality at every time.

The definitions and Green representation agree with the [Berchio, Bonforte, Grillo and Muratori source](https://doi.org/10.1007/s00208-023-02731-6).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
