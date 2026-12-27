# AIM 999 — Nonuniqueness in law for stationary Markov solutions of the fractional stochastic Burgers equation

**Solution claimed** pending independent verification.

[Problem 999 at revision b2ec0fac](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/999-uniqueness-for-stationary-fractional-stochastic-burgers-below-the-critical-threshold.md) asks whether stationary controlled solutions of the fractional stochastic Burgers equation on the circle are unique in law. The revised paper gives a negative answer for the entire stated range. For every $1/2<\theta<3/4$ it constructs two stationary time-homogeneous Markov processes on the slope alone whose laws differ on every interval $[0,T]$ with $0<T<\infty$. Since the problem imposes no Markov requirement, these laws also give counterexamples in the original class.

[Paper](https://yuiyuiui.github.io/AI4MResearch/papers/nonuniqueness-stationary-fractional-burgers/)

Theorem 1.1 uses the circle of length $2\pi$ and the prescribed mean-zero spatial white noise with identity covariance. In both laws the integrated drift is the limit in probability, uniformly in time after testing, of the specified sharp Fourier cutoffs. It has a continuous distribution-valued version, starts at zero and has zero quadratic variation after testing. The natural forward and backward martingales have bracket $2t\|A^{\theta/2}f\|_2^2$ with the required reversed drift $-(B_T-B_{T-t})$.

The Markov property is stated at deterministic times in the natural filtration of the slope. The revision couples observations on adjacent intervals and distinguishes the Markov laws by two-time correlations. Theorem 8.1 retains the original construction of two stationary laws that agree on all windows of length at most $T/2$ but differ on $[0,T]$. The answer to Problem 999 requires no selection by a prescribed regularization.

OpenAI Codex developed the argument, drafted the manuscript and checked the proof. Independent verification is pending.

## Keywords

Fractional stochastic Burgers equation, nonuniqueness in law, stationary controlled solutions, Markov solutions, time reversal, spatial white noise, Brownian bridges.

The AI4MResearch release is at commit `b7a214988e6eed5d02f2fdee1fd8d3c0065cae0a`.
