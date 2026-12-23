# Comparison with AIM problem 165

The paper's Theorem 1 addresses the marked planar gas in the frozen original problem. The positive lower speed bound is part of the target. [Original problem at the fixed revision](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/165-stationary-noncolliding-billiards.md) · [Manuscript](paper.pdf)

| Original requirement | Where the proof supplies it |
| --- | --- |
| One law of a nonempty locally finite subset of the plane with velocity marks | Section 4 constructs one Borel pushforward law from the compact quotient. Separation gives local finiteness. A strict window hit, full support and spatial ergodicity give almost sure nonemptiness. |
| Deterministic positive lower and finite upper speeds | The direction window (3) bounds the unscaled horizontal speed above and away from zero. The final scaling allows $`m=1/8`$ and $`M=2`$. |
| Distinct velocity vectors for distinct particles | Section 4 rules out coincident lines by the separation estimate and equal slopes for nonproportional direction–moment pairs by the opposite-shear argument and Fubini. |
| Unit separation for every pair and every real time | Section 4 centers one simultaneous intersection and uses the arithmetic inequality (1) to rule out any separation below $`\eta`$. The same deterministic estimate holds at all times, and the final scaling gives unit separation. |
| Spatial translation invariance and ergodicity | Section 3 proves ergodicity of the horizontal one-parameter shear. Section 4 intertwines the full horizontal translation group with the action on the same sampled lattice. |
| Simultaneous planar rotation invariance | Rotations about the time axis preserve both the quotient probability and the direction and moment selection. They act simultaneously on positions and velocities. |
| Stationarity under all free evolution times | Translation by $`-te_3`$ advances the observed slice by $`t`$. The lattice law is invariant under this action, and the scaling leaves the time parameter fixed. |

The compactness input is Mahler's lattice selection theorem. The existence and integration formula for the invariant quotient measure use Folland's Theorem 2.51. The paper proves the compactness of the particular orbit and the ergodicity and separation arguments for the constructed law.
