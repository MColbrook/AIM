# AIM 074 · Global smooth nonuniqueness for hard spheres

**Solution claimed**, pending independent review.

[Problem 074](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/074-inhomogeneous-boltzmann-regularity.md) asks whether every allowed datum admits a unique global smooth solution. The comparison uses revision `b2ec0fac559f532fc0ed04fce81deea0ce07c68b`. [Corollary 4.1 on page 9](main.pdf#page=9) gives a negative answer for pointwise smooth solutions. The [paper](main.pdf) and its [LaTeX source](main.tex) contain the full proof.

## Which solution class?

Here smoothness means joint smoothness in time, position and velocity up to the initial time, with the equation holding pointwise and the gain and loss separately finite at every point. The pinned statement specifies rapid decay and a Gaussian lower bound for the **datum**. It does not impose an energy inequality or rapid decay at later times.

For the same Maxwellian, the paper constructs infinitely many strictly positive solutions with unit mass and a common finite upper bound on energy for all time. Every nonstationary member of this family gains energy and has a positive inverse-sixth-power velocity tail after a chosen delay. An energy inequality or a requirement of propagated rapid decay would exclude those members. Global smoothness for arbitrary data under energy admissibility remains open here. There is no claim of finite-time blowup.

## Comparison with the full statement

| Requirement | Where it is met |
| --- | --- |
| Transport on the three-dimensional torus with three velocity variables | Equation (1.1) and Corollary 4.1. Spatially constant profiles solve the full equation because their transport term vanishes. The problem places no lower bound on spatial variation. |
| Angular-cutoff hard spheres | Equations (1.1) and (2.1) use the given postcollision velocities, relative speed and full sphere of area $``4\pi``$. |
| Strictly positive smooth initial density, rapid decay of all velocity derivatives, Gaussian lower bound | The datum $``\pi^{-3/2}\exp(-\lvert v\rvert^2)``$ in (1.2) is Schwartz, with equality in the lower bound for $``a=\pi^{-3/2}``$ and $``b=1``$. The quantifier includes equilibrium data. |
| Global solutions of the original equation | Section 2 proves pointwise integrability. Section 3 constructs a signed solution and recovers mass one. Sections 4.1–4.3 give strict positivity, continuation on every finite interval and joint smoothness, including at zero velocity and initial time. |
| Failure of uniqueness | In Corollary 4.1 the parameter zero gives the stationary Maxwellian. Positive parameters give different global energy histories from exactly the same initial datum. One datum suffices to contradict the universal assertion of existence and uniqueness. |

The stronger classification in Theorem 1.1 is restricted to nonnegative homogeneous radial profiles from this Maxwellian, smooth in time in the weighted supremum norm $``\sup_{r\ge0}(1+r^2)^3|F(r)|``$. In that class the tail coefficient $``\alpha(t)=\lim_{r\to\infty}r^6 F(t,r)``$ can be any smooth nonnegative function vanishing to all orders at zero. For the second moment $``E(t)=\int_{\mathbb R^3}|v|^2F(t,|v|)\,dv``$, Lemma 2.1 gives $``E'(t)=4\pi^2\alpha(t)``$. A positive coefficient makes the separate energy integrals of gain and loss infinite. Their difference is integrable. The proof truncates the input profile and passes to the limit in a remainder with an integrable bound.

## Prior results and the additional step

[Mischler and Wennberg, Theorem 1.1](https://www.numdam.org/item/AIHPC_1999__16_4_467_0/) gives uniqueness for conservative homogeneous solutions. [Wennberg, preprint Section 3](https://www.math.chalmers.se/Math/Research/Preprints/1998/43.pdf) constructs an initial energy jump from a Maxwellian. [Lu and Wennberg, preprint Theorem 5](https://www.math.chalmers.se/Math/Research/Preprints/1999/61.pdf) gives weak solutions with continuous energy increase on a Cantor set. Neither example supplies the joint smoothness asserted here.

[Jin's note on Problem 366](https://github.com/MColbrook/AIM/blob/24edaadc6bb272737d8da0745c662c992db07b22/research/solutions/366-cutoff-boltzmann-rapid-decay/paper/main.pdf) already gives a short-time smooth solution from this Gaussian with a positive inverse-sixth-power tail. We use its radial reduction, leading operator, approximation by bounded supports and squared-speed regularity argument. A short-time branch alone leaves the global assertion undecided. The present proof computes the energy flux, constructs solutions for prescribed tails with a two-term correction, controls the negative part even at zero tail coefficient and bounds the weighted norm on every finite interval. Equal tails imply uniqueness within the stated radial class.

## Review record

OpenAI Codex developed and checked the argument, compared the target and sources, and wrote the paper. Another Codex session helped search the literature. Two further Codex sessions read the same draft separately. One assessed readability. The other checked the mathematical argument and its fit to the pinned statement in the pointwise class. It reported no major objection and recommended clarifying the time horizon of the bound and the initial derivatives of the energy. The drafting assistant incorporated both reviews in one revision, then checked the resulting text, references and build. All these assessments were by AI. No independent human review or formal verification is claimed.
