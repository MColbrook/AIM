# AIM 056 and pull request 257

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/257/commits/174726c72824ac260df487674755bfeb0e72a76a) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/056-tensor-ray-injectivity.md). [Submitted proof](../../solutions/056-tensor-ray-injectivity/paper/main.pdf).

**Decision** — Solved. The full two-tensor kernel is the symmetrized derivative of smooth one-forms vanishing at the boundary. The manuscript treats every tensor order at least two.

The triangular normal-gauge system is an ordinary differential system with zero boundary data. The near-tangent chords then give vanishing of successive tangential jets, allowing a smooth zero extension to a slightly larger nontrapping manifold without conjugate pairs. Each traversal of the original manifold is a whole chord for the primitive evaluated outside, so its full velocity derivative has compact interior support.

The exterior supporting ball in chord space produces a transported covector. At two distinct times the vertical subspaces of normal Jacobi fields are complementary by absence of conjugate points. Accordingly the covector can annihilate a vertical subspace at only one time, and polynomial subtraction and transport propagate vanishing on the two remaining intervals.

The angular differential identity follows from the two sphere commutators. Local end cutoffs remove the polynomial end data. The principal fourth-order bracket supplies the angular Hessian and mixed derivatives with the indicated positive curvature weight, while the term with a flow covector is controlled by the skew part. The weighted recurrence gives factorial bounds on angular derivatives. Fourier decay and interpolation retain one base derivative on a common holomorphic neighborhood.

In the complex parameter argument the real transport is transverse to the perturbed supporting hypersurface. The weighted closed-range bound and derivative estimate control the logarithm of the least-squares residual, and the half-disk barrier propagates exponential smallness from the known exterior germ. Dyadic unweighting gives holomorphic solutions in both halves. Polynomial growth gives distributional real traces, and real transverse transport identifies them so the extensions glue.

The first negative Laurent coefficient is the diagonal full velocity derivative. Its vanishing for an open set of auxiliary vectors gives vanishing by polarization, ruling out the supporting contact. The resulting fiber polynomial determines the global potential tensor, whose entire boundary value vanishes. The converse follows from integration along each chord.

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
