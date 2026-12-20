# AIM 541 and the quadratic case

[Low-degree convergence of relaxed minimal-deformation surface elements](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/541-low-degree-relaxed-minimal-deformation.md) at revision `b2ec0fac559f532fc0ed04fce81deea0ce07c68b` lists degree two as the remaining case. See [the manuscript](main.pdf), [main source](main.tex) and [arithmetic checks](certificate/).

## Claim and scope

Theorem 1.1 proposes a negative answer to the joint assertion for quadratic elements. It constructs one fixed smooth torus with smooth prescribed tangential velocity, the stationary exact map with smooth inverse and an admissible family of quadratic surface interpolants. The candidate rules out a reflection-symmetric solution remaining nondegenerate throughout the fixed time interval on every sufficiently fine member. Reflection preserves the original equations and initial data, so a unique nondegenerate solution would have that symmetry. The contradiction uses an interior zero of a transverse derivative.

* The two weak equations use reference mass and stiffness, exact integration and the discontinuous geometric unit normal of each current element. The Fourier and heat equations in the proof are comparison equations.
* Section 2 checks shape regularity, quasi-uniformity, the two parametrization bounds and closest-point bijectivity. Higher-order interpolation nodes may move tangentially by order h² in parameters before evaluation on the surface. The ratio of the short edge to h is a positive constant within each family. The proof chooses this constant before refining. It gives no conclusion for a separate rule fixing every higher-order node by projection of a flat midpoint.
* Sections 3–5 describe the short-edge response, incident wave and initial nodal shifts. Sections 6–11 compare the original equations with this wave, tracking the axial motion and the local pressure. Section 12 passes to a limit of hypothetical symmetric solutions and returns to the fixed-width quantifiers.
* Failure of the asserted unique nondegenerate evolution suffices to refute the conjunction. The argument gives no lower bound on the uniform closest-point lifted map error along an evolution that stays regular. It does not classify continuations after degeneration.

## Earlier results

[Gao, Li and Tang](https://doi.org/10.1007/s00211-026-01529-3) prove the high-order result for degrees at least four. [Jin, PR 172](https://github.com/MColbrook/AIM/pull/172), [manuscript at the reviewed commit](https://github.com/yuiyuiui/AIM/blob/71ed609ac0d213f399348e2bf6669767b8444ca0/research/solutions/541-linear-failure-cubic-convergence/paper/manuscript.pdf), gives a degree-one counterexample with persistent lifted error and regular evolution, and a full degree-three estimate with logarithmic loss. The present construction borrows the stationary torus and normal versus tangential decomposition. The proposed quadratic obstruction uses concentration on one pair of elements. [Huang, Li and Tang](https://arxiv.org/abs/2602.14405v1) use a projected normal for a different mean-curvature scheme.

## Evidence and review

**Solution claimed, pending independent review.** OpenAI Codex developed the proposed proof, checked the cited results, wrote and ran the finite arithmetic tests, checked the mathematics and drafted and revised the article. Earlier exploratory calculations motivated compact modes, nodal shifts and scalar concentration. AI assistants worked on aspects of propagation and local response. Two additional AI agents reviewed the same earlier draft on a shared host. One read the complete TeX source for comprehension. The other challenged selected steps, checked citation uses against supplied sources and replayed the three arithmetic commands. The revision clarifies the velocity normalization, the role of the derivative estimate, speed comparison, the far-region weight and the two-face limit. The revised version received author checks only.

The arithmetic checks concern the finite-dimensional symbols and the nodal coupling. They do not check the analytical comparison up to the concentration time. There has been no independent proof audit, human peer review or formal verification.
