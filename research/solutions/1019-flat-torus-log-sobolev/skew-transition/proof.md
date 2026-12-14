# AIM 1019: the half-gap transition for skew planar tori

**Scope.** This is a partial answer to [AIM 1019](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/1019-the-sharp-logarithmic-sobolev-constant-of-a-flat-torus.md) at base `b2ec0fac559f532fc0ed04fce81deea0ce07c68b`. Use period-2π angular coordinates and probability Haar measure. Scale the spectral gap to one and choose a reduced basis of the dual lattice. Its Gram matrix is G(c,d)=[[1,−c],[−c,1+d]], with 0≤c≤1/2 and d≥0. Indeed choose a shortest primitive frequency as the first basis vector and shift/sign the other so the off-diagonal entry is in [−1/2,0]. Conversely these matrices have gap 1: the frequency (k,l) has squared norm k²+l²−2ckl+dl²≥k²+l²−|kl|≥1 for nonzero integer pairs.

**Theorem.** There is a convex, nondecreasing, 2-Lipschitz function b(c) such that α=1/2 exactly when d≥b(c). It vanishes exactly on [0,c₀], with 0<c₀≤1/√10. For c>0, b(c)<c. On the positive branch it is strictly convex and strictly increasing, and at every point with d=b(c)>0 a nonconstant function attains the log-Sobolev inequality. For d>b(c), only constants give equality. At c=8/25, the ratio is strictly below 1/2 for d=1/30000 and equal to 1/2 for d=8/25. In particular this does not give the exact threshold or α below it.

## Linear comparison and the threshold

For real H¹ functions write E_G(f)=⟨∇fᵀG∇f⟩ and D_G(f)=E_G(f)−Ent(f²)/2, the brackets denoting Haar average. By linearizing about 1 in the first x-mode, α≤1/2. For Y=⟨f_y²⟩>0 the requirement D_G(f)≥0 is equivalent to d≥(Ent(f²)/2−⟨f_x²⟩−Y+2c⟨f_x f_y⟩)/Y. If Y=0 the circle inequality already holds. Taking the supremum of these affine functions and zero gives b. Reflecting y makes it enough to consider ⟨f_x f_y⟩≥0, giving monotonicity. Extend this supremum to c∈[0,1]. For d=c the matrix is the convex combination (1−c)I+cK with K=[[1,−1],[−1,2]], an integer shear of the square. Thus both energies satisfy the same inequality against the same entropy and 0≤b(c)≤c on [0,1]. Convex secant comparison with c=1 bounds every slope on [0,1/2] by 2, even at the endpoints.

The [strict normalized circle inequality for nonconstant functions](https://arxiv.org/html/2610.05347v1) gives square strictness by tensorization. In detail, decompose the entropy into the average conditional x-entropy plus the entropy of the y-function ⟨f²⟩_x. Apply the circle inequality in x and to sqrt(⟨f²⟩_x) in y; its derivative energy is at most ⟨f_y²⟩ by Cauchy–Schwarz. If f≥0 depends on x, the first application is strict on a positive measure set of slices; otherwise use strictness in y. Replacing a real H¹ function by its absolute value preserves entropy and energy, and a constant absolute value implies a constant function on this connected torus.

## Local deficit around a constant

For f≥0 close to 1 in H¹, normalize its mean to 1 and write f=1+v+w, with v the specified first harmonics and w orthogonal to them and to constants. First consider metrics near a fixed (c,0), c<1/2, along d=0, taking v in both axial modes. Near a point with d>0 within the reduced chart take only the x-mode. In each case the v-space has frequency weight 1, has no cubic resonance, and the complementary form Q(w)=E_G(w)−⟨w²⟩ is uniformly coercive in H¹ in the indicated neighborhoods (the only unit modes at d=0, c<1/2 are axial, and adding d>0 eliminates all unit modes with nonzero y-frequency).

Taylor expansion gives
```math
D_G(f)=Q(w)-\langle v^2w\rangle+\frac{\langle v^4\rangle}{12}
       +\frac{\langle v^2\rangle^2}{4}
       +o(\|v\|_{H^1}^4+\|w\|_{H^1}^2).
```
For clarity, the raw expansion in h=v+w is E(h)−⟨h²⟩−⟨h³⟩/3+⟨h⁴⟩/12+⟨h²⟩²/4. The pointwise fourth-order remainder of s² log s² at 1 is bounded by C|s−1|⁵ for s≥0, and H¹ embeds into L⁵ in dimension two. Terms beyond those displayed are absorbed by Hölder and Young; e.g. ‖v‖³‖w‖ is little-o of ‖v‖⁴+‖w‖². The estimates are uniform in each specified metric neighborhood.

On the complementary space let A=−L_G−I, where L_G=Σ G_ij∂_i∂_j, and let P be the orthogonal projection onto that space. Complete the square at w₀=A⁻¹P(v²)/2. The deficit equals Q(w−w₀) plus the minimized quartic and the above remainder, which can be measured in ‖v‖⁴+‖w−w₀‖² by uniform coercivity and ‖w₀‖=O(‖v‖²). For v=a cos x the correction is (a²/12)cos 2x, and the minimized quartic is a⁴/12. For d=0 take v=a cos x+b cos y after translating the phases. The projected square consists of (a²/2)cos 2x, (b²/2)cos 2y and ab cos(x±y) with Q weights 3,3,1∓2c respectively. Subtracting ⟨P(v²),A⁻¹P(v²)⟩/4 from the displayed quartic yields
```math
\frac{a^4+b^4}{12}-\frac{c^2}{1-4c^2}a^2b^2 .
```
This is positive definite for c<q=1/√10, uniformly on compact subintervals. For q<c<1/2, equal nonzero small amplitudes and w=w₀ give a smooth strictly violating test.

## Compactness and attainment

Given converging reduced metrics and strictly violating functions, take f_j≥0 with ⟨f_j²⟩=1. Jensen with respect to f_j² dμ gives Ent(f_j²)≤log⟨f_j⁴⟩, so the compact torus Sobolev inequality bounds entropy by C log[C(1+E_j)]. Since E_j<Ent(f_j²)/2, the energies are bounded. After a subsequence, weak H¹ and strong L⁴ convergence give unit norm, convergence of entropy, and a limiting nonpositive deficit. If the limit is 1, the energy tends to zero and the convergence is strong H¹; this contradicts the uniform local positivity just established in either of its positive-quartic regimes.

If b were positive arbitrarily close to c=0, take violating d=0 tests tending to the square. The limit is necessarily constant by square strictness, contradicting the local argument. Hence c₀>0; the negative equal-amplitude quartic for c>q and continuity give c₀≤q. For any fixed c with b(c)>0, take violating tests at d increasing to b(c). The one-wave quartic near the positive boundary excludes a constant limit; the limit therefore attains equality and is nonconstant. Positivity of the square coefficient in (1−c)I+cK forbids such equality at d=c, giving b(c)<c (also automatic when b(c)=0 and c>0). For d>b(c) a zero deficit would force Y=0 by comparison at b(c), and then equality implies constancy on the circle.

At d=0, c<c₀, interpolation with the square also excludes nonconstant equality. If c₀<q, violating d=0 tests for c decreasing to c₀ yield nonconstant equality at (c₀,0) by the positive two-wave quartic there. Any such endpoint equality function, even if c₀=q, gives the lower bound b(c)≥(2J/Y)(c−c₀) for c≥c₀, where J=⟨f_x f_y⟩ and Y>0. Indeed 2c₀J=D_I(f)>0 by square strictness, and D at the new parameters is exactly dY−2(c−c₀)J. This criterion does not decide whether there is an endpoint optimizer when c₀=q.

## No straight segment on the positive branch

If a chord were affine in the positive branch, choose a nonconstant nonnegative equality function f of unit L² norm at an interior point. Affinity of the defect and nonnegativity at both endpoints make it a shared equality function. The Euler equations are −L_{G_i}f=(1/2)f log f² in distributions (with value 0 at f=0). The constrained equation has this form because E=Ent/2 and ⟨f²⟩=1, or directly by differentiating the homogeneous entropy. Since f is in every finite L^p in dimension two and the nonlinearity grows slower than s², elliptic estimates give C¹ regularity, and f is smooth on the open set where f>0.

Subtracting gives L_H f=0 where H=G₂−G₁. The Fourier support is on l=0 or −2Δc k+Δd l=0. Thus f=g(x) if the second line has no nonzero integer points; otherwise f=g(x)+h(kx+ly) with (k,l) the primitive integer direction of that line and l≠0. The projections are C¹, as is seen by averaging the C¹ function over the relevant subtori. On {f>0}, commutation of the two constant-coefficient operators gives L_H(f log f²)=0. The chain rule and the second derivative 2/f there give ∇fᵀH∇f=0, which in this decomposition is −2Δc l g′h′=0. If both summands are nonconstant, choose phases with both derivatives nonzero. The map (x,y)↦(x,kx+ly) is onto; at the chosen point the gradient is nonzero, so f cannot be zero there because it is differentiable and nonnegative. This contradicts the identity. The remaining function of one phase has energy equal to the circle energy multiplied by a frequency weight ≥1, so circle strictness prohibits equality. This rules out a straight positive chord. Convexity and the zero plateau imply strict increase wherever b(c)>0.

## An exact comparison at the same shear

The following replay uses only rational arithmetic. Take f=1+h with h=(cos x+cos y)/13+w/13²+z/13³, where the modes are specified below. Put s=⟨h²⟩. The formula being checked is the upper truncation of D: the term from (1+s)log(1+s)/2 is bounded above by s/2+s²/4−s³/12+s⁴/24. The remaining tail from (1+h)² log(1+h) is at most (1/5)^9/[252(1−1/5)]<3/10⁹ since the sum of absolute Fourier coefficients of h is <1/5.

```python
from collections import defaultdict
from fractions import Fraction as F
modes = [
    (1,0,F(1,13)), (0,1,F(1,13)),
    (2,0,F(1,12*13**2)), (0,2,F(1,12*13**2)),
    (1,1,F(25,18*13**2)), (1,-1,F(25,82*13**2)),
    (2,1,F(275,1224*13**3)), (1,2,F(275,1224*13**3)),
    (2,-1,F(425,32472*13**3)), (1,-2,F(425,32472*13**3)),
]
h = {(sg*x,sg*y): a/2 for x,y,a in modes for sg in (-1,1)}
assert sum(map(abs,h.values())) < F(1,5)
p, m = {(0,0): F(1)}, {}
for k in range(1,9):
    out = defaultdict(F)
    for (i,j), a in p.items():
        for (x,y), t in h.items():
            out[i+x,j+y] += a*t
    p = out
    m[k] = p[0,0]
s = m[2]
energy = sum((x*x+y*y-F(16,25)*x*y)*a*a
             for (x,y),a in h.items())
u = energy-s + s*s/4-s**3/12+s**4/24 - sum(
    F(2*(-1)**(k-3), k*(k-1)*(k-2))*m[k] for k in range(3,9)
)
tail = F(1,5)**9 / (252*(1-F(1,5)))
dy = sum(y*y*a*a for (x,y),a in h.items())
assert u < F(-114,10**9) and tail < F(3,10**9)
assert dy < F(3,1000)
assert u+tail+dy/30000 < F(-11,10**9)
```

Hence D<0 at (8/25,1/30000). At (8/25,8/25), the square/shear combination gives equality of the sharp constant to 1/2. Neither point identifies the exact transition.

The square/shear sufficient region is already covered by [#226](https://github.com/MColbrook/AIM/pull/226); it is only an ingredient here. The new scope is the structure, attainment and strictness of the dividing curve and the explicit interior comparison, not a new proof of the triangle minimum or an evaluation of the sharp value on every torus. Checked AIM's target, [registry](https://clopen.solutions/OP-01345/), primary circle result and related PRs on 14 December 2026. This argument and arithmetic check were developed and checked with AI assistance; no Lean or independent review is claimed.
