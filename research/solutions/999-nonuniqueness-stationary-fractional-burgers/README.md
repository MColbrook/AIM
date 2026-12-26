# AIM 999 — Nonuniqueness in law for the stationary fractional stochastic Burgers equation

**Solution claimed** pending independent verification.

[Problem 999 at revision b2ec0fac](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/999-uniqueness-for-stationary-fractional-stochastic-burgers-below-the-critical-threshold.md) asks whether the stationary controlled solution law is unique below the critical threshold. The answer claimed here is negative for every $1/2<\theta<3/4$ and every finite $T>0$.

[Paper](https://yuiyuiui.github.io/AI4MResearch/papers/nonuniqueness-stationary-fractional-burgers/)

The construction gives two distinct laws on continuous distribution-valued paths on the circle of length $2\pi$. They have the specified spatial white-noise marginals. The integrated drift is the limit in probability, uniformly in time after testing, of the prescribed sharp Fourier cutoffs. It starts at zero, has a continuous distribution-valued version and has zero quadratic variation after testing. The driving martingales have bracket $2t\|A^{\theta/2}f\|_2^2$ in the natural forward and backward filtrations, with the required reversed drift. Both laws are invariant under time shifts of windows inside the horizon.

A martingale observable in the slope path and orthogonal to the prescribed noises allows a change in the coupling of two separated time intervals. The result leaves uniqueness among Markov solutions and selection by a specified approximation procedure undecided.

An AI system developed the mathematical argument, drafted the paper and checked the proof.

## Keywords

Fractional stochastic Burgers equation, stationary controlled solutions, nonuniqueness in law, time reversal, spatial white noise, supercritical dissipation, Brownian bridges.

The AI4MResearch release is at commit `9d6fadea3161d0258eeeea29ff08e878aa8cd2de`.
