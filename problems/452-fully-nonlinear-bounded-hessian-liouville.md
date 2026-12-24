# 452. Bounded-Hessian Liouville rigidity in dimensions three and four

**Area:** Fully nonlinear elliptic PDEs; blow-up analysis

**Status:** 🟡 PARTIAL

**Last checked:** 2026-12-24

## Problem statement

For $`n\in\{3,4\}`$, let $`F\in C^\infty(\mathop{\mathrm{Sym}}\nolimits_n)`$ be uniformly elliptic: there exist $`0<\lambda\le\Lambda`$ such that

```math
\lambda\mathop{\mathrm{tr}}\nolimits N\le F(M+N)-F(M)\le\Lambda\mathop{\mathrm{tr}}\nolimits N\quad(M\in\mathop{\mathrm{Sym}}\nolimits_n,\ N\ge0).
```

If $`u\in C^\infty(\mathbb R^n)`$ satisfies

```math
F(D^2u)=0\quad\hbox{on }\mathbb R^n,\qquad\sup_{\mathbb R^n}|D^2u|<\infty,
```

must $`u`$ be a polynomial of degree at most two? Neither convexity nor concavity of $`F`$ or its zero level set is assumed. The two dimensions are included in one problem, rather than counted separately.

## Application

Entire solutions describe possible limiting profiles in rescaling arguments for nonlinear elliptic models. Rigidity would constrain regularity failures beyond convex constitutive laws.

## References

1. C. Mooney, *Bernstein theorems for nonlinear geometric PDEs* (2024), §2, equation (4) and the discussion following it. [Author manuscript](https://arxiv.org/abs/2407.11903).
2. D. Li and L. Liang, *A new proof for the Liouville theorem of fully nonlinear elliptic equations*, Discrete Contin. Dyn. Syst. B **30** (2025), 4643–4650, Theorem 1.1. [Article](https://doi.org/10.3934/dcdsb.2025071); [preprint](https://arxiv.org/abs/2501.19075).
3. L. Liang, *Liouville theorem for fully nonlinear elliptic equations with the small oscillation and the periodicity in $`x`$ and the periodic right hand term* (2026 preprint), Theorem B and the subsequent hypotheses. [Preprint](https://arxiv.org/abs/2603.10797).

## Status review

**Known cases:** Enrico Caneti constructs a smooth uniformly elliptic operator and a nonquadratic real-analytic entire solution with bounded Hessian in dimension four.

**Remaining target:** Determine whether every smooth bounded-Hessian entire solution for a smooth autonomous uniformly elliptic Hessian operator is quadratic in dimension three.

[Four-dimensional proof](https://zenodo.org/records/25378692) · [Review](../research/solution_reviews/2026-12-24-open-issues/236-review.md) · [Issue #236](https://github.com/MColbrook/AIM/issues/236)

### Earlier status review

**Literature check:** Open in cited literature; no later resolution located.

Mooney explicitly identifies dimensions three and four as open, with dimension two known and counterexamples in higher dimensions. Searches on 2026-09-22 located the 2025 and March 2026 Liouville papers. Reading their hypotheses confirms convexity/concavity restrictions in dimension at least three; their titles alone could misleadingly suggest a resolution. No matching result for smooth, general uniformly elliptic $`F`$ was found.
