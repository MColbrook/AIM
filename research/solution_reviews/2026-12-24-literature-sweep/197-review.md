# AIM 197 — The logarithmic correction to dilute Bose-gas energy

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solution claimed**

The manuscript claims the specified logarithmic coefficient with an $`O(\rho a^3)`$ remainder in the normalized energy bracket.

Xiuzhi Yang, *Wu’s logarithmic correction for the dilute Bose gas*, proposed theorem and thermodynamic transfer section. [Source](https://github.com/HandsomeSteven666/wu-logarithmic-correction-dilute-bose-gas/tree/2b5b371724243685e4c294833dc921b2535ff727) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/197-wu-bose-energy.md#problem-statement)

## Statement comparison and outstanding proof checks

The scattering equation in the manuscript, $`(-2\Delta+V)f=0`$, gives the AIM scattering length. The manuscript takes the thermodynamic limit before dilution and asserts the same value for periodic conditions with the periodized potential. Its potential class includes the smooth radial nonnegative compactly supported class in AIM. The remainder would be smaller than the required logarithmic scale. The published upper bound alone leaves the lower bound to prove. Checking the proposed continuum many-body lower estimate and boundary-condition transfer in full is outstanding. [AIM issue 266](https://github.com/MColbrook/AIM/issues/266) links the candidate and describes the scope of its finite checks.

The [issue audit](../2026-12-24-open-issues/266-review.md) gives the scope of the completed thermodynamic upper estimate and the successful coefficient quadrature and vertex enumeration for Yang’s candidate. The continuum Hamiltonian estimates remain the outstanding part of the claimed lower bound.
