# Concordance with AIM 449

This submission addresses [problem 449 at revision b2ec0fac559f532fc0ed04fce81deea0ce07c68b](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/449-gaussian-gabor-hexagonal-optimality.md). The normalized statement block has SHA-256 `1961e140c7a4ed9ebd78b8479e2848644967841ad9d9cece17183a852cce3e94`.

| Original problem | Theorem 1 and its proof |
| --- | --- |
| Gaussian $``g(t)=2^{1/4}e^{-\pi t^2}``$ | The same normalized window and time-frequency shifts $``M_\omega T_x``$ are used. |
| Every real $``\delta>1``$ and full-rank $``\Lambda\subset\mathbb R^2``$ of covolume $``1/\delta``$ | The critical strip, 2,210 contiguous real-density cells, and the overlapping analytic high-density regime cover the whole parameter range. Shortest-vector reduction preserves every permitted lattice up to changes of basis and orthogonal equivalence. |
| The greatest lower bound and least upper bound on $``L^2(\mathbb R)``$ | The spectral endpoints of the exact normalized operator are taken over all physical phases. Both bounds receive the same scaling factor. Matrix truncations enter the proof only through outward errors or variational tests. |
| The displayed hexagonal lattice at equal covolume | The adjoint normalization preserves shape. The zero deformation is precisely the metric of that hexagonal lattice. |
| $``B_\Lambda/A_\Lambda\ge B_{\Lambda_{\rm hex}}/A_{\Lambda_{\rm hex}}``$ | The proof yields a strict sign of $``A_*B_Q-B_*A_Q``$ for positive deformation and equality at zero deformation. |

The scalar theta-sum result of Bétermin, Faulhuber and Steinerberger applies to the frame comparison through the spectral formulas in their Appendix A.1 for reciprocal covolume in $``2\mathbb N``$. The present proof gives a comparison of the exact operator endpoints at all real densities above one. [Prior result and its application to Gabor frames](https://doi.org/10.1017/fmp.2026.10040).

[Paper](paper/main.pdf), [certificate instructions](README.md).
