# AIM 197 · Thermodynamic upper bound and proposed lower bound

The AI review matched Theorem 1 of [Brooks, Oldenburg, Saint Aubin and Schlein](https://pmc.ncbi.nlm.nih.gov/articles/PMC13714126/) to [AIM 197](../../../problems/197-wu-bose-energy.md). It also checked the scope and selected calculations of [Xiuzhi Yang's pinned manuscript](https://github.com/HandsomeSteven666/wu-logarithmic-correction-dilute-bose-gas/tree/2b5b371724243685e4c294833dc921b2535ff727), reported in [issue #266](https://github.com/MColbrook/AIM/issues/266).

The published upper bound covers the nonnegative radial smooth compactly supported potentials in AIM and uses the scattering equation $`(-\Delta+V/2)f=0`$. The density is fixed through the thermodynamic limit before it tends to zero. The bound on the normalized error is $`O(\gamma)`$ for $`\gamma=\rho a^3`$, so it is $`o(\gamma|\log\gamma|)`$ as requested for the upper estimate.

The [proposed theorem](https://github.com/HandsomeSteven666/wu-logarithmic-correction-dilute-bose-gas/blob/2b5b371724243685e4c294833dc921b2535ff727/manuscript/overview.tex) has the same order of limits and coefficient and would supply the lower estimate with an $`O(\gamma)`$ error. The proposed reduction uses local particle counts and centered moments, two square completions, and a dyadic bound on the analytic remainders. The coefficient quadrature and finite vertex enumeration from the candidate release ran successfully. The results were a numerical discrepancy of about $`1.1\times10^{-14}`$ in the coefficient script and the prescribed six-power lower threshold in every enumerated vertex case. These runs check the stated finite calculations.

The application to the continuum Hamiltonian still needs a complete audit, in particular the uniform estimates that identify and bound all remainder terms after localization and the absorption estimates in the centered-energy quotient. The published upper bound is the established part of the AIM entry.

Reviewed 2026-12-24.
