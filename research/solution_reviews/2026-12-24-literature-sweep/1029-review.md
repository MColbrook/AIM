# AIM 1029 — An asymptotic Courant bound for boundary nodal domains

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solved**

On the Euclidean annulus with inner radius $`1/2`$ and outer radius 1, every real Steklov eigenbasis has boundary nodal count-to-index limit superior $`4/3`$.

Zikang Deng, *Counterexamples to the asymptotic boundary nodal bound for Steklov eigenfunctions*, Theorem 1.1, pp. 108–110. [Source](https://doi.org/10.5281/zenodo.24585439) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/1029-an-asymptotic-courant-bound-for-boundary-nodal-domains.md#problem-statement)

## Proof audit

The annulus is a fixed smooth connected domain and the potential is zero. For frequency $`m\ge1`$ I checked the two outward normal signs, the weighted two-circle Dirichlet-to-Neumann matrix and its characteristic polynomial. Both radial entries of every eigenvector are nonzero, so an angular sine-cosine combination has $`2m`$ nodal arcs on each circle. Each radial branch has real multiplicity two. The lower branch lies just below $`m`$ and the upper branch just above $`2m`$, with exponentially small errors. Thus all sufficiently high eigenspaces are single-frequency and the branch counts give spectral index asymptotic to $`3m`$ and $`6m`$, respectively. Counting both boundary components gives $`4m`$ nodal domains, yielding limit superior $`4/3>1`$ with the AIM index convention.
