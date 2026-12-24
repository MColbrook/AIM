# AIM 922 — An integrable weak gradient for the uncentered cube maximal function

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solved**

The uncentered cube maximal operator has an $`L^1`$ distributional gradient with the required dimensional bound on $`W^{1,1}`$ inputs.

Zikang Deng, *An integrable weak gradient for the uncentered cube maximal function*, Theorem 1.1, pp. 74–76. [Source](https://doi.org/10.5281/zenodo.24585439) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/922-an-integrable-weak-gradient-for-the-uncentered-cube-maximal-function.md#problem-statement)

## Proof audit

The argument uses whole-space open axis-parallel cubes and averages of $`|f|`$. Weigt's published variation theorem supplies a locally BV representative with the required total variation bound. I checked that the scale-truncated maximal functions are Lipschitz by translating each admissible cube and using the $`L^1`$ translation estimate for $`|f|`$. At the Sobolev representative's Lebesgue points, the maximum equals either that representative or a fixed positive-scale truncation. The exceptional set is $`\mathcal H^{d-1}`$-null. Approximate continuity of the maximal function at those points follows by splitting cubes into large, intermediate and small scales and using the weak $`(1,1)`$ estimate on a shrinking ball for the small ones.

Coarea gives equality of BV derivative measures on sets of equal approximate limits. It also gives absolute continuity of the BV variation measure with respect to $`\mathcal H^{d-1}`$. The countable contact sets cover all points outside the exceptional set, and each contact derivative is absolutely continuous with respect to Lebesgue measure. Thus the singular part vanishes globally, giving the claimed distributional gradient bound.
