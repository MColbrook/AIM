# AIM 1019 — a smaller upper bound for the triangular flat torus

This AI-assisted supplementary calculation concerns
[AIM problem 1019 at b2ec0fac559f](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/1019-the-sharp-logarithmic-sobolev-constant-of-a-flat-torus.md).
It strengthens the explicit upper bound from [Colbrook's existing manuscript, §3](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/research/solutions/1019-flat-torus-log-sobolev/aim1019.tex) on **the same** triangular-dual torus:
`alpha(T) < 237/500 = 0.474`, compared with the previous `1296/2669` certificate.
It also enlarges the interval of explicit skew-metric counterexamples.
The result is a partial bound, not a determination of the sharp constant or a claim of independent peer review or Lean verification.

## Trial function

Use angular coordinates x,y modulo 2π, normalized volume, and the inverse
metric G_c with diagonal entries 1 and off-diagonal entries −c. Take

- g₁ = cos x + cos y + cos(x+y);
- g₂ = cos(x−y) + cos(2x+y) + cos(x+2y);
- g₃ = cos(2x) + cos(2y) + cos(2x+2y);
- u = (3/4)(1 + (7/20)g₁ + (1/40)g₂ + (1/100)g₃).

The first sum is in [−3/2,3]: putting s=(x+y)/2 and t=(x−y)/2 gives
2 cos s cos t + 2 cos² s − 1, bounded below by 2r²−2r−1 ≥ −3/2 with r=|cos s|.
The other sums each have absolute value at most 3. Thus 1/4 ≤ u ≤ 7/4.
Write z=u−1, so |z|≤3/4. The rescaling by 3/4 leaves the energy-to-entropy
ratio unchanged because both quantities scale quadratically.

## Rational certificate

For h(z)=(1+z)² log((1+z)²), multiplying the log series by 2(1+z)² yields
coefficients 2 and 3 in degrees 1 and 2, and
4(−1)^(k+1)/(k(k−1)(k−2)) in degree k≥3. With N=24, the absolute tail is
bounded by 4(3/4)^(N+1) / ((N+1)N(N−1)(1−3/4)), uniformly on the torus.
The average of each z^k is its zero Fourier coefficient, obtained by
convolving the rational coefficient list of z k times.

Put m=∫u² dμ. Orthogonality gives
m=(3/4)²(1+(3/2)((7/20)²+(1/40)²+(1/100)²)). To bound m log m from above, use
the degree-N Taylor polynomial of log(1+w), w=m−1, plus the error bound
|w|^(N+1)/((N+1)(1−|w|)), and multiply by m>0. Subtract this upper bound and
the uniform h-tail bound from the polynomial average of h. The resulting
rational number L is a lower bound on Ent(u²).

For c=1/2, the three shells have Laplacian eigenvalues 1, 3 and 4.
Orthogonality then gives E(u,u)=134757/1280000. The attached standard-library
script verifies L>2221/10000 and E(u,u)<(237/500)L by exact rational
arithmetic, with no numerical quadrature. From the variational definition,
alpha(T)≤E(u,u)/Ent(u²)<237/500.

Run `python3 certificate.py` in this directory. It checks the amplitude
range, series tail estimates and final rational inequalities. The
variational argument above is not mechanically verified by the script.

## Other skew metrics

The eigenvalues of a mode (m,n) are m²−2cmn+n². Among the three cosine
modes in each shell, the sums of these eigenvalues are respectively
2(2−c), 6(2−c) and 8(2−c). Hence E_c(u,u)=E_(1/2)(u,u)(2−c)/(3/2), with
unchanged entropy. The strict bound becomes alpha(T_c)<(79/250)(2−c).
As in Colbrook's §4, the spectral gap is min(1,2(1−c)), for 0≤c<1.
Comparing on either side of c=1/2 shows alpha(T_c)<lambda(T_c)/2 for
33/79 ≤ c ≤ 92/171, including the endpoints by strictness of the new bound.
This contains the earlier certified interval (787/1728, 941/1805).

The exact logarithmic Sobolev constant remains open here, including for
the triangular-dual torus. The numerical search only suggested trial
coefficients; the reported certificate is rational and reproducible.
