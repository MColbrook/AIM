# AIM 951 — Does the fractional Laplacian recover all singular variation?

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solved**

A continuous compactly supported $`BV`$ function on the line has singular derivative of mass one and zero normalized fractional-Laplacian limit.

Zikang Deng, *An endpoint fractional Laplacian formula and singular continuous variation*, Theorem 1.1, pp. 77–79. [Source](https://doi.org/10.5281/zenodo.24585439) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/951-does-the-fractional-laplacian-recover-all-singular-variation.md#problem-statement)

## Proof audit

The operator uses the normalization in AIM. The construction freezes binary digits at positions $`4^m`$ in a uniform random expansion and subtracts the uniform distribution function from the resulting distribution function. The surviving prefixes occupy sets of lengths $`2^{-m}`$, and single-point probabilities tend to zero, so the singular derivative is a nonatomic probability measure. The subtraction makes the function compactly supported without changing that singular part.

The finite-stage distribution has density $`2^m`$ on the surviving intervals, giving squared $`L^2`$ derivative norm $`2^m-1`$. Coupling the binary expansions gives the distribution-function $`L^1`$ error bounded by $`2^{1-4^{m+1}}`$ with a uniform variation bound. I checked the two operator estimates: one splits the difference kernel using the minimum of the translation and $`L^1`$ bounds, and one uses Plancherel on a compact interval and the integrable far tail off it. Choosing $`m=\lfloor\log_2(1/(1-\alpha))\rfloor`$ makes both normalized contributions vanish for the full limit $`\alpha\uparrow1`$. The proposed right-hand side remains $`2/\pi`$.
