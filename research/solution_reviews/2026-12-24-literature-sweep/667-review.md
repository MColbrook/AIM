# AIM 667 — Does Cameron–Martin coercivity ensure a strong posterior mode?

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solved**

A posterior on $`c_0`$ with a continuous potential and a unique coercive Onsager–Machlup minimizer has no strong mode.

Zikang Deng, *A posterior with a Gaussian prior and Cameron–Martin quadratic coercivity but no strong mode*, Theorem 1.1, pp. 13–16. [Source](https://doi.org/10.5281/zenodo.24585439) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/667-does-cameronmartin-coercivity-ensure-a-strong-posterior-mode.md#problem-statement)

## Proof audit

The diagonal Gaussian has full support. Its coordinate scales are $`\sigma_1=1`$ and $`\sigma_j=2^{-j}`$ for $`j\ge2`$. The potential has negative bumps of depth at most $`n^2`$ in disjoint first-coordinate intervals of radius $`r_n=e^{-2n^2}`$ about $`n`$. A bump turns on only if the weighted square norm of a separate block of $`64n^2`$ coordinates is at least $`16n^2`$. On Cameron–Martin vectors this gives $`I(h)\ge(7/16)\|h\|_E^2`$, so zero is its unique minimizer. The negative bumps are locally finite and $`\sum_n e^{n^2}r_n<\infty`$ gives finite posterior mass.

In the ball of radius $`r_n`$ about $`ne_1`$, scale the block far enough down the diagonal that conditioning the Gaussian coordinates to the ball retains the block's weighted square norm above the full-depth threshold with probability at least one half. This follows by Chebyshev for the unconditioned block and a union bound for its truncation. Translating the first coordinate to $`n`$ gives the Gaussian factor $`e^{-n^2/2-nr_n}`$ as a lower bound on the density ratio, while the potential increases the density there by $`e^{n^2}`$. Any fixed center, by local boundedness of the weight and maximality of the centered Gaussian ball mass, has a ratio to these moving ball masses tending to zero along $`r_n`$. This excludes every strong mode.
