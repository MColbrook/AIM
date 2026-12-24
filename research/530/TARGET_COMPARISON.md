# Target comparison

Problem 530 is frozen at commit `b2ec0fac559f532fc0ed04fce81deea0ce07c68b`. The table refers to the manuscript. [Frozen problem](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/530-rational-gaussian-mle-classification.md) · [Manuscript](paper/paper.pdf)

| Requirement | Result in the manuscript |
| --- | --- |
| Every integer $`m\ge2`$ on the complex space of symmetric $`m\times m`$ matrices | Section 1 states the full domain. Theorem 1 is uniform in this range. |
| Nonzero rational $`\Phi`$, homogeneous of degree $`-m`$ for every nonzero complex scale | Section 3.1 proves nonvanishing and computes the degree of (4) as $`md-m(d+1)=-m`$. |
| Independent-coordinate trace gradient, with factor $`1/2`$ off the diagonal | Section 1 gives the entry convention. Section 3.1 identifies the gradient through $`dL=\mathop{\mathrm{tr}}(M\,dS)+\mathop{\mathrm{tr}}(S\,dM)`$ and the trace pairing. |
| Determinant equality as a rational-function identity with exact scale | Section 3.1 fixes $`\det M/\Pi`$ by evaluation in (5) and derives $`-\nabla_S\Phi/\Phi=mM/L`$. Taking determinants gives exactly (4). |
| Explicit algebraic data that construct solutions | Section 2 specifies a homogeneous prime divisor, local column lattices, and an evaluation pair. Equation (3) is a finite affine linear system. Its free coefficients give (4) without a nonlinear identity test on the output. |
| Every rational solution arises, with arbitrary degrees and nonlinear images | Section 3.2 clears the logarithmic gradient to obtain $`M=QK`$, and recovers every parameter by factoring $`\det M`$ and performing local row and column reduction. The input degree $`d=\deg Q-1`$ is unrestricted. Neither direction assumes a model dimension or linearity. |
| Unrestricted solution | Section 3.2 gives $`Q=\det S`$, $`M=\mathop{\mathrm{adj}}S`$, and $`d=m-1`$. |
| Nonlinear example | Section 4 exhibits an input lattice producing a solution whose projective concentration image has conic Zariski closure. |

The parametrization is stated and proved for the determinant version of the equation. The references to Gaussian likelihood models and the curve classification in Section 1 supply its context. The proof in Section 3 develops the local ring and matrix reduction it needs.
