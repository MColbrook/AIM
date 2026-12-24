# AIM 226 · Single-orbit Sobolev growth claim

The AI review compared [Xi Chen's preprint, version 2](https://hexagonmath.org/2612.00529v2) with [AIM 226](../../../problems/226-cubic-nls-unbounded-orbit.md), as reported in [issue #227](https://github.com/MColbrook/AIM/issues/227). Theorem 1.1 uses the defocusing cubic equation on the $`2\pi`$-periodic square torus. It asserts that one smooth datum gives a global trajectory whose $`H^s`$ norm tends to infinity for every $`s>1`$. In particular, the result as stated implies the $`H^2`$ limsup for a single datum.

The review checked the passage from finite extensions to one smooth orbit in Sections 2.5–2.6. Under the extension hypothesis, the perturbations to the initial data can be made summably small in increasingly strong Sobolev norms. Continuity of the flow at the previously fixed observation times carries the large-norm lower bounds to the limiting datum, which is smooth. The stronger divergence claim further uses lower bounds on Fourier projections uniform over the terminal phase torus, so it supplies eventual bounds on the entire time intervals rather than just a sequence of observations.

The remaining argument to audit is the proof of Proposition 7.6. The fixed-datum proof requires its finite extensions at arbitrarily high accuracy in the initial norm while preserving large terminal amplitudes. This in turn uses the frequency construction and normal form in Sections 3–6, the phase-uniform inverse of Proposition 7.1, and the nonlinear correction of Proposition 7.4. The review establishes the statement match and checks the conditional passage to a single trajectory. The finite-extension construction remains an unverified part of this claim.

Reviewed 2026-12-24.
