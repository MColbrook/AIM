# AIM 351 and pull request 260

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/260/commits/3209b1d9ccfab04babbfef8cfcb76e7fd2e43157) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/351-can-one-small-initial-velocity-component-prevent-navierstokes-blow-up.md). [Submitted proof](../../solutions/351-vanishing-initial-component/paper/main.pdf).

**Decision** — Partially resolved. Velocities arising from compactly supported smooth solenoidal data with zero initial third component are dense in the stated solenoidal homogeneous H¹ space at arbitrarily short times. A negative answer to AIM 351 follows if the specified nonzero backward discretely self-similar profile exists. The profile existence remains unresolved in this audit.

The fast-variable expansion includes the leading interaction of the generated vertical velocity with the original horizontal oscillations. Projecting the horizontal corrector gives a vertical component of order N⁻¹. The remaining residual has the stated time-integral bounds. The L² and H¹ energy estimates give existence through the oscillatory interval, and a heat restart on its second half yields strong H¹ convergence.

The dual cone argument uses sine and cosine together to cancel the mixed oscillatory terms. After mollification, monotonicity and L² integrability force the first two components of the separating field to vanish. Solenoidality then forces the third to vanish. A finite partition of unity in the target parameter and distinct input frequencies give a common time and continuous approximation.

Under the profile hypothesis, the compact-perturbation estimate for the one-period map gives a finite-dimensional spectral correction. The forward and backward sequence sums yield the continuous correction, which is matched exactly by Brouwer’s theorem. Scaling the successive periods gives the stated H¹ blow-up rate and the Fujita–Kato integral contradiction. This checks the implication with the profile as a hypothesis.

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
