# AIM 1066 — Can a smooth boundary wavemaker extinguish every compactly supported KdV wave on the half-line?

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solved**

For any nonzero nonnegative smooth compactly supported initial wave on the right half-line, exact extinction by a smooth compactly supported Dirichlet control is impossible at every finite time.

Zikang Deng, *An exponential-moment obstruction to exact null control for KdV on the right half-line*, Theorem 1.1, pp. 116–118. [Source](https://doi.org/10.5281/zenodo.24585439) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/1066-can-a-smooth-boundary-wavemaker-extinguish-every-compactly-supported-kdv-wave-on-the-half-line.md#problem-statement)

## Proof audit

The equation and the data and control classes agree with AIM. The weighted regularity input is Bona, Sun and Zhang's Theorem 1.8(i) at Sobolev order four, with compactly supported compatible data. Uniqueness identifies the weighted solutions for each fixed positive exponential weight with the same trajectory. Weight one unit larger than the moment justifies differentiation, integration by parts, and vanishing boundary terms at infinity.

Integrating the equation against $`e^{\lambda x}`$ gives the linear moment rate $`\lambda^3+\lambda`$. The nonlinear contribution is the sum of the nonnegative boundary square and a nonnegative weighted square integral. The remaining boundary terms have magnitude at most $`C(1+\lambda^2)`$, with $`C`$ fixed once the control and final time are fixed. If the terminal state vanished, the exponential time factor would give an upper bound $`C/\lambda`$ on the initial moment. The initial mass on an interval away from zero makes that moment grow exponentially as $`\lambda\to\infty`$. This proves the obstruction for every fixed candidate control.
