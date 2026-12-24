# AIM 620 · Multimarginal Minty counterexample

The AI review checked Albert Howard's [AI-assisted submission](https://github.com/user-attachments/files/36293658/AIM-620-Albert-Howard.pdf) in [issue #229](https://github.com/MColbrook/AIM/issues/229) against [AIM 620](../../../problems/620-a-multimarginal-minty-converse.md). The PDF SHA-256 is `b6946556998084f2198116e1a702673771640985dea4af8f5e1566ad987ca842`.

In $`(\mathbb R^2)^3`$, use $`P=((2,-1),(0,1),(1,1))`$, its opposite, and $`R=((1,1),(0,1),(-1,0))`$. With $`Q_i(d)=\langle d_i,\sum_{j\ne i}d_j\rangle`$, the independent integer computation gives
```math
\begin{array}{c|ccc}
  d&Q_1(d)&Q_2(d)&Q_3(d)\\
  \hline
  2P&0&0&8\\
  P-R&0&0&0\\
  P+R&0&2&2
\end{array}
```
All cuts for three coordinates are singleton cuts or their complements. Thus the three tuples are $`c`$-monotone. For an added tuple $`y`$ with sum zero, comparisons with both $`P`$ and $`-P`$ give $`Q_i(y-P)+Q_i(y+P)=-2\|y_i\|^2`$ for $`i=1,2`$. Hence the first two coordinates vanish, so the third vanishes as well. The third cut against $`R`$ then fails since $`Q_3(R)=-1`$.

Chain unions preserve all pairwise inequalities. Zorn's lemma therefore supplies a genuinely maximal extension of the three tuples that still omits zero from the sum range. For larger $`N`$, append zeros. Every cut among the original three tuples still reduces to a cut on the first three indices, and comparison with both signs of $`P`$ forces every prospective zero-sum tuple to vanish at the padded coordinates as well. The cut arithmetic was also checked exactly for $`N=3,4,5,6`$. In a larger Hilbert space take an orthonormal plane. The squared norms in the exclusion argument still control all components of $`y`$.

Reviewed 2026-12-24.
