# Stable manifold widths of Besov balls

**AIM 542 · Solution claimed.** [Problem at b2ec0fac559f532fc0ed04fce81deea0ce07c68b](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/542-stable-manifold-widths-besov.md) · [Proof](main.pdf) · [Source](main.tex)

Theorem 1 gives an affirmative answer. The constants may depend on the fixed tuple, including the distance to the critical embedding line. The result covers the Besov question on the cube. The broader question about other smoothness classes is outside the claim.

## Target and proof

| Requirement | Treatment in the paper |
| --- | --- |
| Unit cube, integer dimension at least one, all $`1\le p,q,r\le\infty`$, $`s>0`$ and $`s>d(1/q-1/p)`$ | Section 1 states the same hypotheses and the difference norm with $`m=\lfloor s\rfloor+1`$, $`\Omega_{mh}`$ and $`0<u\le1`$. Lemma 2 works on the cube, including the endpoints. |
| All $`q\ge p`$ | Section 2 uses local projections and the norm induced by $`L^p`$. This includes $`p=1`$ and the pair $`q=p=\infty`$. |
| $`q<p=\infty`$ | Proposition 4 sums the contributions of matching labels and bounds interference by a summable series. Section 3 uses a first crossing on a nested sequence of cubes to detect a difference larger than the permitted error. A countable infimum defines a Lipschitz decoder on the entire parameter space. |
| $`q<p<\infty`$ | Proposition 5 provides exact sparse reconstruction. For every permitted choice of coordinate seminorms the encoder estimate has only a small error in $`\ell_p`$ beyond the coordinatewise bound. The decoder inequality selects one such choice for any pair of parameter vectors. Section 5 takes their maximum in the unconditional coefficient norm, preserving both Lipschitz estimates across resolutions. |
| $`n`$ real parameters, one norm per $`n`$, one fixed stability bound, every $`n\ge1`$ | Each resolution $`J`$ costs at most $`C_4 2^{Jd}`$ parameters and gives error at most $`C_5 2^{-Js}`$. The end of Section 5 uses contractive padding and handles small $`n`$ by zero maps. There is no prescribed Euclidean norm or computational efficiency claim. |

## Prior results

The question is the Besov part of [Cohen, DeVore, Petrova and Wojtaszczyk, §6.4](https://arxiv.org/abs/2009.09907). Their Theorem 4.1 supplies the Hilbert case from entropy. The continuous upper bound of [DeVore, Kyriazis, Leviatan and Tikhomirov](https://doi.org/10.1007/BF02071385) and [Siegel's Theorem 2](https://arxiv.org/abs/2402.04407v4) give the sharp order for ordinary manifold widths. Siegel's lower bound applies by continuity and inclusion of the ball with the longer scale integral. [Petrova and Wojtaszczyk, §6](https://arxiv.org/abs/2111.01341) compare decoder-only and stable widths.

The proposed contribution is the two-sided Lipschitz **upper** construction, especially sparse coding with a dimension cost depending on the ambient-to-sparsity ratio and its use without a growing stability loss across levels. The proof uses familiar expander and soft thresholding ideas, with references in Sections 2 and 5. It proves the needed coding and approximation estimates directly.

## Review scope

OpenAI Codex developed the argument, checked source passages and drafted the text. Separate fresh-context AI readers examined the same TeX draft for mathematical objections and for comprehension. The mathematical review covered the upper proof and the implication of the stated lower bound. The cited lower theorem was checked separately against the preprint by the drafting AI. The revision added the compactness argument, fixed the step radius in the local approximation proof and clarified the difference identity, the rank estimate and the transition back to functions. The drafting AI checked the revisions. The readers shared a host, and their feedback is advisory. No human referee review, formal verification or independent certification is claimed.

Build from this directory with `latexmk -pdf main.tex`. The bibliography is included in the source.
