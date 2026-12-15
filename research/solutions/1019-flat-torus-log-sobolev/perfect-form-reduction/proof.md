# AIM 1019: finite perfect-form reduction in each dimension

**Scope.** A partial result for [AIM 1019](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/1019-the-sharp-logarithmic-sobolev-constant-of-a-flat-torus.md) at base b2ec0fac559f532fc0ed04fce81deea0ce07c68b. In each fixed dimension the infimum of the logarithmic Sobolev constant divided by the spectral gap is achieved by at least one torus whose **frequency** Gram form is perfect. In dimension three the torus with body-centered cubic **period** lattice therefore attains the minimum, and the minimum is <0.448 by the rational certificate below. In dimension four at least one minimizing frequency lattice is of type A4 or D4. This does not assert uniqueness, rank A4 against D4, or give the exact numerical three-dimensional value.

## Reduction to vertices

Identify a torus with angular coordinates of period 2π, with normalized Haar probability and positive definite frequency Gram matrix G. The energy is E_G(f)=⟨∇fᵀG∇f⟩ and the gap is min over nonzero k∈Zⁿ of G[k]=kᵀGk. Uniform scaling multiplies both constants by the same factor. Write F(G)=inf E_G(f)/Ent(f²), over positive entropy H¹ test functions; on gap-one forms F is the target ratio. F is concave (an infimum of linear functionals) and monotone for positive semidefinite increments. It is invariant under integral changes of basis.

Work in the Ryshkov set G[k]≥1 for all nonzero k, with G positive definite. Recall its local polyhedrality and that its vertices are the perfect forms (see [Schürmann, §§3–4](https://arxiv.org/abs/0901.1587)). We give the finite descent explicitly, without assuming the entropy infimum has a minimizing function.

Start with any gap-one form. If its active rank-one matrices kkᵀ, G[k]=1, do not span the symmetric matrices, choose a nonzero symmetric H orthogonal to their span. The line G+tH is feasible for small |t|: near a positive definite matrix only finitely many k can have bounded G[k], and those finitely many inactive constraints have a strict margin. Follow this line in both directions as far as feasible. The original active equalities are maintained, so the gap remains 1.

A finite endpoint is positive definite and feasible. Indeed it is a positive semidefinite limit; the unit ellipsoids along the line contain no nonzero integer point in their interiors, so Minkowski's convex body theorem bounds their volumes by 2ⁿ and gives a positive lower bound for det(G+tH). At a finite endpoint some additional inequality becomes active, by the same local finiteness and margin argument. Its normal does not annihilate H, because it changed strictly from the starting point, so it increases the rank of the active span.

If both endpoints are finite, concavity places F at one of them no higher than F at the current point. If one side is unbounded, orient H so this side is t≥0. Then H[k]≥0 for all integer k by sending t to infinity in the feasibility inequalities. Homogeneity on rational vectors and density make H positive semidefinite, so the finite endpoint on the other side is no worse by monotonicity. Both sides cannot be unbounded unless H=0. Thus each step increases active rank without increasing F, and after at most n(n+1)/2 steps we arrive at a vertex. Voronoi finiteness (see Schürmann, §4) gives a finite set of gap-one perfect forms up to integral basis change. Its minimum is therefore attained and equals the infimum over all gap-one tori. The argument only proves the existence of a perfect minimizing form.

## Low dimensions

The [Nebe–Sloane perfect lattice table](https://www.math.rwth-aachen.de/homes/Gabriele.Nebe/LATTICES/perfect.html) gives A3 alone in dimension three and A4 and D4 in dimension four. A Gram representative of gap-one A3 is (I+J)/2, where J is the all-ones 3×3 matrix (take e_i−e_4 divided by √2 in the sum-zero subspace). Up to scale another basis is (1,1,0), (1,0,1), (0,1,1), which generates the even-sum integer lattice in three dimensions. This is face-centered cubic. Its ordinary dual is the union of Z³ and its translate by (1/2,1/2,1/2), hence body-centered cubic. The physical period lattice is the dual of the frequency lattice up to scale. The similarly named [Epstein zeta optimization](https://arxiv.org/abs/2612.01679) concerns a different objective, and is not used here.

## A compact reproducible three-dimensional upper bound

Set x₄=0 and use the six shortest cosine modes cos(x_i−x_j), i<j. Define X as twice their sum, so X=|Σ exp(ix_i)|²−4 lies in [−4,12], and −L_G X=X. Take f=P(X)/4000, with P(X)=4000+740X+39X². This polynomial is increasing on the range of X, with 0.416≤f≤4.624. One can average using four independent angles, since subtracting the fourth angle produces three independent uniform differences. If R_b(j) is the j-th moment of the squared length of a sum of b independent unit complex numbers, then R_1(j)=1 and R_b(j)=Σ_k binom(j,k)² R_(b−1)(k) by phase cancellation in the two multinomial expansions. The binomial translation by −4 gives all moments of X. For energy, integrating by parts gives ⟨X H(X)⟩/4000², with H′=(P′)² and H(0)=0.

Let m=⟨f²⟩, u=1−f/5 and q=m/25. Then Ent(f²)=2⟨f² log(1−u)⟩−m log q. For K=24, use −log(1−u)≤Σ_(k=1)^K u^k/k + u^(K+1)/[(K+1)(1−u)] and −log q≥2Σ_(j=0)^(K−1) t^(2j+1)/(2j+1), where t=(1−q)/(1+q). Both follow directly from their positive series; in the first tail replace every subsequent denominator by K+1. Since 1−u=f/5, the tail in the expectation is polynomial as well. The following exact rational replay verifies energy 130461/200000, entropy >1457/1000 and ratio <56/125.

```python
from fractions import Fraction as Q
from math import comb

K, N = 24, 52
R = [1] * (N + 1)
for b in range(2, 5):
    R = [sum(comb(j,k)**2 * R[k] for k in range(j+1))
         for j in range(N+1)]
mom = [sum(comb(j,k)*(-4)**(j-k)*R[k] for k in range(j+1))
       for j in range(N+1)]
def mul(p, q):
    out = [0] * (len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            out[i+j] += a*b
    return out
def mean(p):
    assert len(p) <= len(mom)
    return sum(a*mom[i] for i,a in enumerate(p))

P, U = [4000,740,39], [16000,-740,-39]
P2 = mul(P,P)
m = Q(mean(P2), 4000**2)
der_sq = mul([740,78], [740,78])
energy = sum(Q(a*mom[i+2], (i+1)*4000**2)
             for i,a in enumerate(der_sq))
assert m == Q(299071,160000) and energy == Q(130461,200000)
up, low = [1], Q(0)
for k in range(1,K+1):
    up = mul(up,U)
    low -= Q(2*mean(mul(P2,up)), 4000**2*k*20000**k)
up = mul(up,U)
low -= Q(10*mean(mul(P,up)), 4000*(K+1)*20000**(K+1))
q = m/25
t = (1-q)/(1+q)
low += 2*m*sum(t**(2*j+1)/(2*j+1) for j in range(K))
assert low > Q(1457,1000)
assert energy < Q(56,125)*Q(1457,1000)
```

The upper bound is not an equality certificate and does not compare the actual minima in dimensions two and three. Checked the AIM target, related pull requests and the lattice references on 15 December 2026. This is an analytical proof with an exact arithmetic replay, developed and checked with AI assistance, not a Lean formalization or an independently reviewed result. No change to the catalogue status is proposed.
