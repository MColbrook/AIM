# AIM 1054 — Exponential decay for all amplitudes of a damped semilinear wave

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solved**

A fixed analytic nonlinearity with full damping on the flat three-torus admits energy ratios approaching one at every prescribed positive time.

Zikang Deng, *Failure of energy-uniform decay for a damped semilinear wave equation*, Theorem 1.1, pp. 113–115. [Source](https://doi.org/10.5281/zenodo.24585439) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/1054-exponential-decay-for-all-amplitudes-of-a-damped-semilinear-wave.md#problem-statement)

## Proof audit

The example uses $`\beta=1`$, constant damping 3 on the whole torus, and a sign-preserving cubic times an even sum of Gaussian bumps at $`\pm b_n`$, where $`b_{n+1}=b_n^2`$. The Gaussian series converges normally, and domination by the full integer Gaussian sum gives the real growth bounds required with $`p=4`$. Coercivity holds and all geodesics meet the damping region.

I checked the spatially constant ODE. The potential up to $`2b_n`$ is at least $`e^{-1}b_n^3`$ from one bump. Between $`2b_n`$ and $`b_n^{5/4}`$ the force is at most the amplitude, by separation of the centers, so the increase of potential on this interval is $`O(b_n^{5/2})`$. Starting at the right endpoint with zero speed, the integrating-factor inequality for $`a'+a`$ keeps the amplitude above the left endpoint until at least $`\log(b_n^{1/4}/2)`$. This time tends to infinity. At each fixed time the energy ratio therefore tends to one, which contradicts any exponential decay estimate uniform in initial energy.
