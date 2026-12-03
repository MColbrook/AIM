# 449. Hexagonal optimality for Gaussian time-frequency sampling

**Area:** Applied harmonic analysis and communication channels

**Status:** 🟠 SOLUTION CLAIMED

**Last checked:** 2026-12-03
## Problem statement

Put $`g(t)=2^{1/4}e^{-\pi t^2}`$. For each $`\delta>1`$ and full-rank lattice $`\Lambda\subset\mathbb R^2`$ of covolume $`1/\delta`$, let $`A_\Lambda,B_\Lambda`$ be the largest lower and smallest upper constants in

```math
A_\Lambda\|f\|_2^2\le\sum_{(x,\omega)\in\Lambda}\left|\int_{\mathbb R}f(t)\overline{e^{2\pi i\omega t}g(t-x)}\,dt\right|^2\le B_\Lambda\|f\|_2^2\qquad(f\in L^2(\mathbb R)).
```

These frame bounds are positive and finite. Let

```math
\Lambda_{\rm hex}=\delta^{-1/2}(2/\sqrt3)^{1/2}\begin{pmatrix}1&1/2\\0&\sqrt3/2\end{pmatrix}\mathbb Z^2.
```

Is $`B_\Lambda/A_\Lambda\ge B_{\Lambda_{\rm hex}}/A_{\Lambda_{\rm hex}}`$ for every such lattice and every $`\delta>1`$?

## Application

The ratio measures how unevenly Gaussian time-frequency measurements respond to signal directions. Minimizing it improves the stability of reconstruction and the robustness of pulse-shaped communication schemes in dispersive channels.

## References

1. T. Strohmer and S. Beaver, [Optimal OFDM design for time-frequency dispersive channels](https://doi.org/10.1109/TCOMM.2003.814200), *IEEE Transactions on Communications* **51** (2003), 1111–1122, discussion of Gaussian lattice design.
2. M. Faulhuber, [The Strohmer and Beaver Conjecture for Gaussian Gabor Systems — A Deep Mathematical Problem(?)](https://arxiv.org/abs/1905.05051), *SampTA* (2019), §III, Conjectures III.1–III.2; [published article](https://doi.org/10.1109/SampTA45681.2019.9030963).
3. M. Faulhuber, A. Gumber and I. Shafkulovska, [The AGM of Gauss, Ramanujan’s corresponding theory, and spectral bounds of self-adjoint operators](https://doi.org/10.1007/s00605-024-02051-0), *Monatshefte für Mathematik* (2025), §§6–7.

4. L. Bétermin, M. Faulhuber and S. Steinerberger, [A variational principle for Gaussian lattice sums](https://doi.org/10.1017/fmp.2026.10040), *Forum of Mathematics, Pi* **14** (2026), e22, Theorem 1.1 and Appendix A.1.

## Status review

**Known cases:** At even integer densities, the exact scalar spectral formulas combined with the theta-sum theorems in [Montgomery's work](https://doi.org/10.1017/S0017089500007047) and [Bétermin–Faulhuber–Steinerberger](https://doi.org/10.1017/fmp.2026.10040) give the asserted condition-number inequality.

**Solution claim:** Kaiwen Jin proposes a computer-assisted proof for every real density greater than one. The paper compares the exact spectral endpoints over all phases and treats all full-rank lattice shapes. It gives equality precisely for orthogonal images of the specified hexagonal lattice. [Paper](../research/solutions/449-gaussian-gabor-hexagonal-optimality/paper/main.pdf), [target comparison](../research/solutions/449-gaussian-gabor-hexagonal-optimality/TARGET_COMPARISON.md), [reproduction and review](../research/solutions/449-gaussian-gabor-hexagonal-optimality/README.md).
