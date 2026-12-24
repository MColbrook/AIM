# AIM 939 · Diagonal concavity counterexample

The AI review independently checked the counterexample in the [note submitted by Orbitalmoss](https://github.com/user-attachments/files/35477830/note.pdf) in [issue #195](https://github.com/MColbrook/AIM/issues/195). The reviewed PDF has SHA-256 `a8cd996940f54762621a0dddc4b74c255c567b8ca60ca6ab7f9f6235e27866c9`. The counterexample alone settles the implication in [AIM 939](../../../problems/939-diagonal-concavity-for-sums-of-elementary-symmetric-polynomials.md).

For $`n\ge p\ge4`$, choose $`f_a=\sigma_1+\sigma_3`$, which is allowed since the AIM exponent is $`1/p`$ even with a vanishing leading coefficient. Its diagonal is $`P(t)=At+Bt^3`$, where $`A=n`$ and $`B=\binom n3`$. For $`p=4`$, expansion gives
```math
P P''-\tfrac34(P')^2=-\tfrac34(A-Bt^2)^2.
```
For larger $`p`$ the subtracted coefficient $`1-1/p`$ increases, so the numerator stays nonpositive.

If full concavity held, continuity would extend its inequality to the closed orthant by taking limits of positive points. Restricting to $`(s,s,2,0,\ldots,0)`$ gives $`h(s)=2+2s+2s^2`$. At $`s=0`$ the numerator $`hh''-(1-1/p)(h')^2`$ equals $`4+4/p>0`$. It stays positive at small positive $`s`$, in contradiction with concavity of the root. The diagonal identity and the sign on the slice were also checked with exact rational arithmetic for $`n=p=4`$. This example concerns the stated diagonal-concavity hypothesis.

Reviewed 2026-12-24.
