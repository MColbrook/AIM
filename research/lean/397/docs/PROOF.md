> **AI-written (Claude Opus 5.6). Aligned with the Lean proof on 27 December 2026. Two AI reviews (19, 20) then compared it with Lean and asked for corrections; those are made here and have not been rechecked. No human review. AIM397 NOT CERTIFIED.**
> The Lean files in this package are what was machine-checked. This text describes that proof. If the two differ, the Lean files decide.
> An earlier version of this text (SHA-256 `92acde679e42531e21cf4addf1ce4457f6ec29e1bdd2aef9582e33d653a827a7`) argued several steps by other routes. Reviews 06 and 07 are about that earlier version, not this one. Section 11 lists what changed.
> No claim of novelty or priority is made.

# AIM 397: a proof of existence of a counterexample at α = 9/5

**How to read the Lean names.** Names in `code` are Lean declarations, given without their namespace; the file or folder is named with them. "Not transcribed" means that Lean proves the step but this text does not reproduce the argument. `AIM397/Interface.lean` states the result of each section as `Sec1Series`, `Sec1Kernels`, `Sec3`, …, `Sec9`. `AIM397/Assembly.lean` combines them.

## 0. Statement

**The question.** Fix α ∈ (1,2). For real q ∈ L^∞(0,1) and λ ∈ ℂ let u_q(·,λ) be the unique continuous solution on [0,1] of

  u(x) = x + (1/Γ(α)) ∫_0^x (x−t)^{α−1} (q(t)−λ) u(t) dt.  (0.1)

Put Δ_q(λ) = u_q(1,λ), and let S_α(q) be the multiset of all complex zeros of Δ_q, each repeated according to its order. AIM 397 asks whether, for every α ∈ (1,2) and all real bounded measurable q_1, q_2, S_α(q_1) = S_α(q_2) implies q_1 = q_2 almost everywhere.

**Theorem.** Let α = 9/5. There is a real continuous function p on [0,1], not identically zero, with Δ_p(λ) = Δ_0(λ) for every λ ∈ ℂ.

**Consequence.** For q_1 = p and q_2 = 0 the entire functions coincide, so S_α(q_1) = S_α(q_2), with multiplicity and with all complex zeros included. The set {p ≠ 0} is nonempty and relatively open in [0,1], so it has positive measure. The answer to the question as stated would therefore be negative.

In Lean the theorem is `theorem_M`, and the consequence is `theorem_M'`, `theorem_N` and `theorem_N_not_target` (`AIM397/Final.lean`, `AIM397/Assembly.lean`). Existence and uniqueness of u_q is `theorem_A` (`AIM397/Foundations.lean`).

**Plan.** Section 1 fixes the kernels. Section 2 proves that a certain function N_B has a nonreal zero z with Re z > 3/2. Section 3 gives the behaviour of N_A and N_B at infinity and fixes a line Re P = γ. Section 4 sets up the spaces X and Y. Section 5 writes the equation Δ_p = Δ_0 as Φ(p) = 0. Sections 6–8 show that Φ is a C¹ map near 0 whose derivative L is onto with kernel of dimension at least 2. Section 9 shows that small solutions of Φ(p) = 0 do satisfy Δ_p = Δ_0. Section 10 concludes.

**Conventions.** Throughout

  α = 9/5, β = α−1 = 4/5, c = sin(π/5)/π = −sin(πα)/π > 0, G = 2cos(π/5) = 2cos(πα) = (1+√5)/2.

So G² = G+1. Powers and logarithms are principal. C denotes a constant that may change from line to line; it never depends on n, λ or ρ. (Jf)(t) = f(1−t). Convolution on the half-line is (f*g)(x) = ∫_0^x f(x−t)g(t)dt. E_{a,b}(z) = Σ_{k≥0} z^k/Γ(ak+b).

---

## 1. Kernels

### 1.1 The Volterra series

For λ ∈ ℂ put e(x) = x^{α−1}E_{α,α}(−λx^α) and w(x) = xE_{α,2}(−λx^α) (`eKer`, `wKer`).

**Lemma 1.1** (`theorem_A`; `lemma_1_1_equiv` and `lemma_1_1_unique` in `Kernels/Conv.lean`, `lemma_1_1_series` in `Kernels/Series.lean`; `Sec1Series`). For q ∈ L^∞(0,1), (0.1) has exactly one continuous solution, and it is the unique continuous solution of u = w + e*(qu). Moreover Δ_q = Σ_{n≥0} f_n, absolutely, with f_0 = Δ_0 = w(1) and, for n ≥ 1,

  f_n(λ) = ∫_{Σ_n} e(l_0)e(l_1)⋯e(l_{n−1}) w(l_n) ∏_{h=1}^n q(x_h) dl,  x_h = l_h + l_{h+1} + … + l_n.  (1.1)

Here Σ_n = {l_0,…,l_n ≥ 0, Σl_i = 1} carries Lebesgue measure dl in any n of the n+1 coordinates (the choice does not matter; its total mass is 1/n!). Δ_q is entire.

*Proof.* *Existence and uniqueness.* The right side of (0.1) defines a map of C([0,1],ℂ) to itself. If |q−λ| ≤ Q_λ almost everywhere, its n-th iterate has Lipschitz constant A^n/n! with A = Q_λ/Γ(α). For large n this is below 1, so there is exactly one fixed point.

*The second equation.* Let k(x) = x^{α−1}/Γ(α). The series give, term by term, e = k − λk*e (`eK_resolvent`) and w = x − λk*w = x − λe*x (`wK_resolvent`, `wK_eq_sub`). Equation (0.1) reads u + λk*u = x + k*(qu). Applying h ↦ h − λe*h turns it into u = w + e*(qu). This operation is inverted by h ↦ h + λk*h, so the two equations are equivalent.

*The series.* Replace q by a bounded Borel function equal to it almost everywhere (`exists_repr`). Let J_n(x) be the simplex integral (1.1) with total length x in place of 1 (`JJ`). Then J_0 = w, and peeling off the length l_0 gives J_{n+1} = e*(qJ_n) (`JJ_succ`). If |e|,|w| ≤ E and |q| ≤ Q on [0,1], induction gives |J_n(x)| ≤ E^{n+1}Q^nx^n/n! (`JJ_bound`). Substituting the equation into itself n times leaves a remainder of at most (EQ)^nU/n! with U = sup|u| (`remainder_bound`). So u(1) = ΣJ_n(1). By definition J_n(1) is the simplex integral (1.1). For λ in a bounded set E is bounded, so the series converges locally uniformly. Each f_n is entire (`fN_entire`), and so is Δ_q (`char_entire`). ∎

### 1.2 The kernels on the negative axis

Put d(r) = r^{2α} − Gr^α + 1 = (r^α − e^{iπ/5})(r^α − e^{−iπ/5}), which is positive for r ≥ 0, and

  a(r) = r^α/d(r), b(r) = r^{α−2}/d(r),
  A(x) = c∫_0^∞ e^{−xr}a(r)dr, B(x) = c∫_0^∞ e^{−xr}b(r)dr (x ≥ 0).

**Lemma 1.2** (`lemma_1_2`, `lemma_1_2_b`, `integral_a`, `integral_b` in `Kernels/NegAxis.lean`). For x ≥ 0, x^{α−1}E_{α,α}(x^α) = e^x/α − A(x) and xE_{α,2}(x^α) = e^x/α − B(x). In particular c∫a = c∫b = 1/α.

*Proof.* No inverse Laplace transform is used. Both sides are shown to have the same Laplace transform at p = 3, 4, 5, …, and that determines them.

*Two Stieltjes integrals* (`stieltjes_a`, `stieltjes_b`). For real p > 1,

  c∫_0^∞a(r)dr/(p+r) = 1/(α(p−1)) − 1/(p^α−1), c∫_0^∞b(r)dr/(p+r) = 1/(α(p−1)) − p^{−1/5}/(p^α−1).

Let m = 1 for a and m = 4/5 for b, and integrate

  G_m(ζ) = e^{mζ}/((e^{αζ}−1)(e^ζ−p))

around the rectangle [−T,T]×[−π,π] with T > log p. The solutions of e^{αζ} = 1 have imaginary part a multiple of 2π/α = 10π/9 > π, so the only poles are 0 and log p. They are simple, with residues 1/(α(1−p)) and p^{m−1}/(p^α−1) (`GG_box`). On the horizontal sides, G_m(x−iπ) − G_m(x+iπ) = −2i sin(π/5)·e^xj(e^x)/(p+e^x) with j = a or b (`jump_a`, `jump_b`). The vertical sides tend to 0 as T → ∞ (`GG_left`, `GG_right`). With r = e^x the residue theorem gives −2i sin(π/5)∫_0^∞j(r)dr/(p+r) = 2πi·(sum of the residues), which is the claim since c = sin(π/5)/π.

*Laplace transforms.* By Fubini the transform of A at p is c∫a(r)dr/(p+r), and likewise for B (`lap_laplace`). So for p > 1 the transforms of the right sides are 1/(p^α−1) and p^{−1/5}/(p^α−1). Termwise integration gives ∫_0^∞e^{−px}x^{b−1}E_{α,b}(x^α)dx = p^{α−b}/(p^α−1) (`sk_laplace`), which is the same for b = α and b = 2.

*Uniqueness* (`laplace_unique`). Let D be the difference of the two sides. It is continuous for x > 0 (and up to 0), with |D(x)| ≤ Ce^{3x/2}, and ∫_0^∞e^{−(n+3)x}D(x)dx = 0 for all integers n ≥ 0. Put t = e^{−x} and g(t) = t²D(−log t), a continuous function on [0,1] with g(0) = 0. All its moments ∫_0^1t^ng(t)dt vanish, so g = 0 by Weierstrass approximation.

At x = 0 the left sides vanish, which gives c∫a = c∫b = 1/α. ∎

Hence for λ = −ρ^α with ρ > 0 (`eq_1_2`),

  e(y) = ρ^{1−α}[e^{ρy}/α − A(ρy)], w(y) = ρ^{−1}[e^{ρy}/α − B(ρy)].  (1.2)

### 1.3 The symbols and the dilation operators

Put N_A(s) = ∫_0^∞ a(r)(1+r)^{−s}dr and N_B(s) = ∫_0^∞ b(r)(1+r)^{−s}dr. Both converge absolutely and are analytic for Re s > −4/5, take real values for real s, and satisfy N(s̄) = conj N(s) (`Kernels/Symbols.lean`, `NonrealZero/Kernel.lean`).

**Lemma 1.3** (`lemma_1_3`). 0 < N_A(s) < N_B(s) for real s > 0.

*Proof.* Positivity is clear. By Lemma 1.2, ∫(b−a)dr = 0, and b−a = b(1−r²). Hence N_B(s) − N_A(s) = ∫[(1+r)^{−s} − 2^{−s}] b(r)(1−r²) dr. The factors (1+r)^{−s} − 2^{−s} and 1−r² have the same sign, so this is positive. ∎

For functions f on (0,1) put, for 0 < v < 1,

  (T_Af)(v) = ∫_0^∞ f(v/(1+r)) a(r)dr/(1+r), (T_Bf)(v) = ∫_0^∞ f(v/(1+r)) b(r)dr/(1+r).

Whenever the integrals converge, T_At^{s−1} = N_A(s)t^{s−1} and T_Bt^{s−1} = N_B(s)t^{s−1} (`T_A_cpow`, `T_B_cpow`).  (1.3)

With r = e^y − 1 we get N_B(P) = ∫_0^∞e^{−Py}H_0(y)dy and N_A(P) = ∫_0^∞e^{−Py}H_1(y)dy (`N_B_laplace'`, `N_A_laplace`), where

  H_0(y) = e^y r^{−1/5}/d(r), H_1(y) = e^y r^{9/5}/d(r), r = e^y − 1.  (1.4)

---

## 2. A nonreal zero of N_B, by hand

**Proposition 2.1** (`existsUnique_zero`, `exists_nonreal_zero` in `NonrealZero/Main.lean`). N_B has exactly one zero z in the disc |P − P_0| < 3/10, P_0 = 19/10 + (73/10)i. In particular N_B(z) = 0, Re z > 8/5 > 3/2 and Im z > 7.

### 2.1 An exact decomposition

Put y_1 = ℓ − iπ/18 with ℓ = log(2cos(π/18)), and

  M(P) = Γ(4/5)(P − 9/10)^{−4/5}, R(P) = (1/(αc)) e^{iπ/9} e^{−y_1P}.

**Lemma 2.2** (`decomposition`, `epsBar` in `NonrealZero/Contour.lean`). If P = σ+iτ with σ ≥ 1 and τ > 0, then N_B(P) = M(P) + R(P) + ε(P) with

  |ε(P)| ≤ ε̄(σ,τ) := GΓ(13/5)τ^{−13/5} + Γ(14/5)τ^{−14/5}/90 + (5/19 + 1/(σ−9/10))e^{−πτ/2}.

*Proof.* Subtract the model before moving the path. Put

  D_P(y) = e^{−Py}H_0(y) − e^{−(P−9/10)y}y^{−1/5}  (`DD` in `NonrealZero/Strip.lean`).

The model integral ∫_0^∞e^{−(P−9/10)y}y^{−1/5}dy is M(P), the gamma integral in the half-plane Re P > 9/10 (`mdl_laplace`). D_P extends continuously by 0 to the corner y = 0 (`DD_corner`). Apply the residue theorem to D_P on the rectangle 0 ≤ Re y ≤ T, −π/2 ≤ Im y ≤ 0, with T larger than the real part of the pole y_1 found in (i) (`rect_residue`).

*(i) The pole* (`phi_ne_zero`, `resid_eq`). In the closed half-strip with y ≠ 0 we have Im r = e^{Re y}sin(Im y) ≤ 0, and r > 0 if Im y = 0. So arg r ∈ (−π,0] and the principal powers are analytic. d(r) = 0 means r^{9/5} = e^{±iπ/5}. With arg r ∈ (−π,0] this forces arg r = −π/9 and |r| = 1, that is, r_1 = e^{−iπ/9}. Since 1 + e^{−iπ/9} = 2cos(π/18)e^{−iπ/18} = e^{y_1}, the only pole is y_1, which is interior and simple. As dy = dr/(1+r), the residue of e^{−Py}H_0 is

  e^{−Py_1} r_1^{−1/5}/d′(r_1), d′(r_1) = αr_1^{4/5}(e^{−iπ/5} − e^{iπ/5}) = −2iα sin(π/5) r_1^{4/5}.

So −2πi·Res = (π/(α sin(π/5))) r_1^{−1}e^{−Py_1} = R(P). The residue theorem now reads

  ∫_0^T D_P(y)dy − R(P) = ∫_0^T D_P(u−iπ/2)du + i∫_{−π/2}^0 D_P(T+is)ds − i∫_0^{π/2}D_P(−is)ds.

*(ii) The segment y = −is, 0 < s ≤ π/2* (`seg_bound`). Here r = e^{−is}−1, |r| ≤ s, and r/y = e^{y/2}q with q = sin(s/2)/(s/2) ∈ (0,1]. So with w = r^{9/5} and φ = d(r) = w² − Gw + 1,

  D_P(y) = e^{−(P−9/10)y}y^{−1/5}·(Q/φ − 1), Q = q^{−1/5}, Q/φ − 1 = ((Q−1) − w(w−G))/φ.

- *Sector* (`sector_re`). Re r ≤ 0, Im r < 0 and Im r ≤ Re r. So arg r ∈ [−3π/4,−π/2], the angle (9/5)arg r lies in [−27π/20,−9π/10], and Re w ≤ 0.
- *Quadratic* (`quad_bounds`). Write w = x+iy′ with x ≤ 0. Then

    |φ|² = 1 + 2G(−x) + (G²+2)x² + (G²−2)y′² + 2G(−x)|w|² + |w|⁴,
    G²|φ|² − |w−G|² = 2G(G²−1)(−x) + (G⁴+2G²−1)x² + (G⁴−2G²−1)y′² + 2G³(−x)|w|² + G²|w|⁴.

  With G² = G+1 we have G²−2 = G−1 > 0 and G⁴−2G²−1 = G−1 > 0, so every coefficient is nonnegative. Hence |φ| ≥ 1, |φ| ≥ |w|² and |w−G| ≤ G|φ|.
- *The factor Q* (`q_pow_bound`). With t = s² ≤ 2.4675 we have q ≥ 1−t/24, and (1−t/24)(1+t/18) = 1 + t/72 − t²/432 ≥ 1 since t ≤ 6. So q(1+t/90)⁵ ≥ 1, that is, 0 ≤ Q−1 ≤ s²/90.

Since |w| ≤ s^{9/5}, these give |Q/φ − 1| ≤ s²/90 + Gs^{9/5}. As |e^{−(P−9/10)y}| = e^{−τs}, the segment contributes at most ∫_0^∞e^{−τs}s^{−1/5}(Gs^{9/5} + s²/90)ds = GΓ(13/5)τ^{−13/5} + Γ(14/5)τ^{−14/5}/90.

*(iii) The bottom y = u − iπ/2, u ≥ 0* (`bottom_bound`). Here Re r = −1 and Im r = −e^u, so r is in the same sector and |φ| ≥ |w|² = |r|^{18/5}. Since |r| ≥ e^u, |H_0| ≤ e^u|r|^{−19/5} ≤ e^{−14u/5}. With σ ≥ 1 the first part of D_P is at most e^{−πτ/2}e^{−19u/5}. The model part is at most e^{−πτ/2}e^{−(σ−9/10)u}, because |y| ≥ 1. The integral is at most (5/19 + 1/(σ−9/10))e^{−πτ/2}. The second term is the price of subtracting the model on the whole path.

*(iv) The far side* (`right_bound`). For T ≥ 2 the integrand is at most 2T^{−1/5}, so this side tends to 0. Let T → ∞. ∎

### 2.2 Rational bounds for the constants

Each bound is a Lean lemma in `NonrealZero/Numerics.lean`, or in `NonrealZero/Main.lean` for (i) and (j). Lean proves them with ordinary Mathlib arithmetic: no `native_decide`, interval certificate or outside computation. The notes give Lean's route in outline. The individual rational checks are not all transcribed.

**(a) cos 10° and ℓ** (`cos10_bounds`, `ell_bounds`). Put κ = cos 10°. From 4κ³ − 3κ = cos 30° = √3/2 and 1.73205 < √3 < 1.732051,

  0.9848 < κ < 0.98481.

A Taylor polynomial of exp of degree 7 with remainder at most |x|⁸/30000 (`exp_poly`) gives −0.01532 < log κ < −0.0153. As ℓ = log 2 + log κ,

  0.67782 < ℓ < 0.67785.

**(b) 1/(αc) = (5π/9)/sin 36°** (`sin36_bounds`, `ac_bounds`). 0.58778 < sin 36° < 0.58779, and so

  2.9692 < 1/(αc) < 2.9694.

**(c) |R(P_0)|** (`RP0_bounds`). |R(P_0)| = (αc)^{−1}e^{−E} with E = (19/10)ℓ + 73π/180 ∈ (2.5619, 2.5621). From 7.38905 < e² < 7.38906, 1.754 < e^{0.5619} and e^{0.5621} < 1.7544 we get 12.9603 < e^E < 12.9634. Therefore

  0.2290 < |R(P_0)| < 0.2292.

**(d) Γ(4/5)** (`Gamma45_bounds`). Put Π = ∏_{k=0}^{9}(k + 4/5), so 1951127 < Π < 1951128, and X = Γ(54/5) = Π·Γ(4/5). Log-convexity of Γ gives X⁵ ≤ Γ(10)Γ(11)⁴ and Γ(11)⁵ ≤ X⁴Γ(59/5) = (54/5)X⁵, where Γ(10) = 362880 and Γ(11) = 3628800. So 2254400 < X < 2289800 and

  1.1554 < Γ(4/5) < 1.1736.

**(e) |M(P_0)|** (`MP0_bounds`). Put S = P_0 − 9/10 = 1 + (73/10)i, so |S|² = 54.29. Then |S|^{4/5} is the fifth root of 54.29², which lies in (4.941, 4.943). Hence

  0.2337 < |M(P_0)| < 0.2376.

**(f) The angle** (`argS_bounds`, and inside `FP0_bound`). Lean bounds the argument of S:

  π/2 − 10/73 < arg S < π/2 − 0.136.

The angle θ between M(P_0) and −R(P_0) is, modulo 2π, θ = (73/60)π − (73/10)ℓ + (4/5)arg S. It satisfies |θ| ≤ 0.0221. Lean proves no sharper two-sided bound, and none is needed.

**(g) F = M + R at P_0** (`FP0_bound`).

  |F(P_0)| ≤ ||M|−|R|| + |R||θ| < (0.2376 − 0.2290) + 0.2292·0.0221 < 0.0137.

**(h) F′(P_0)** (`y1_norm`, `FP0'_bound`). M′ = −(4/5)M/S and R′ = −y_1R = −y_1(F−M). So F′(P_0) = M(P_0)(y_1 − (4/5)/S) − y_1F(P_0). Here |y_1| ≤ 0.7 and Re(y_1 − (4/5)/S) = ℓ − 0.8/54.29 ≥ 0.663. So |F′(P_0)| ≥ 0.2337·0.663 − 0.7·0.0137, and

  |F′(P_0)| > 0.1453.

**(i) F″ on the disc |P−P_0| ≤ 3/10** (`FF''_bound`, `FF_taylor`). There |P − 9/10| ≥ 7, and 7^{4/5} ≥ 4.74. So |M″| ≤ (36/25)·1.1736/(4.74·49) ≤ (36/25)·0.0051. Also |R″| ≤ |y_1|²|R(P_0)|e^{0.7·0.3} ≤ 0.49·0.2292·1.234. Together |F″| ≤ 0.1461, and

  |F(P) − F(P_0) − F′(P_0)(P−P_0)| ≤ (1/2)(0.3)²·0.1461 < 0.0066  (Lean states ≤ 0.0066).

**(j) ε̄ on the larger disc |P−P_0| ≤ 7/10** (`eps_bound`). The proof of Proposition 2.1 differentiates ε, so the bound is needed on a disc larger than 3/10. There σ ≥ 1.2 and τ ≥ 6.6. Lean uses (5/33)^{13/5} ≤ 0.0074, also for the smaller power 14/5, together with G ≤ 1.6181, Γ(13/5) ≤ 1.516, Γ(14/5) ≤ 2, e^{−πτ/2} ≤ 0.0000455 and 5/19 + 1/(σ−9/10) ≤ 3.6. So

  ε̄ ≤ 1.6181·0.0074·1.516 + 0.0074·2/90 + 3.6·0.0000455 ≤ 0.0185.

### 2.3 Proof of Proposition 2.1, by a contraction

Put A_0 = F′(P_0) (only in this subsection; A_0 is an operator from Section 6 on). Let P and P′ range over the closed disc 𝔻 of radius 3/10 about P_0, and ε = N_B − F.

- By (i), |F′(P) − A_0| ≤ 0.1461·0.3 = 0.04383 (`FF'_close`).
- Around each P ∈ 𝔻 the circle of radius 2/5 lies in the disc of (j). Cauchy's estimate gives |ε′(P)| ≤ 0.0185/0.4 = 0.04625 (`eps_deriv`).
- So |N_B′(P) − A_0| ≤ 0.0901 on 𝔻 (`deriv_close`).

Let T(P) = P − N_B(P)/A_0. Its fixed points are the zeros of N_B.

*T maps 𝔻 into its interior* (`TT_maps`). A_0(T(P)−P_0) = −[N_B(P) − A_0(P−P_0)], and by (g), (i), (j)

  |N_B(P) − A_0(P−P_0)| ≤ 0.0185 + 0.0066 + 0.0137 = 0.0388 < 0.04359 = 0.3·0.1453 < 0.3|A_0|.

*T contracts* (`TT_contract`). |T′| = |N_B′ − A_0|/|A_0| ≤ 0.0901/0.1453 < 0.63 on the convex set 𝔻.

By Banach's fixed point theorem T has exactly one fixed point z in 𝔻, and it lies in the open disc. In the open disc Re P > 1.6 and Im P > 7. ∎

Also N_B′(z) ≠ 0 (`deriv_ne_zero`), as 0.0901 < 0.1453; this is not used later.

---

## 3. Behaviour at infinity, and the line Re P = γ

**Lemma 3.1** (`N_A_asymp`, `N_B_asymp`, `lemma_3_1` in `Kernels/Asymptotic.lean`). Uniformly on Re P ≥ 1,

  |N_B(P) − Γ(β)P^{−β}| ≤ C|P|^{−β−1}, |N_A(P)| ≤ C|P|^{−β−2}.

*Proof.* By conjugation let P = σ+iτ with τ ≥ 0. Two regimes are treated in different ways (`regimes`). In both, bounded |P| costs only a constant, because |N(P)| ≤ ∫ of the kernel (`sym_bdd`, `small_range`).

*0 ≤ τ ≤ σ.* Stay on the real path. For y > 0, |H_0(y) − y^{−1/5}| ≤ 10y^{4/5}e^{36y/5} and H_1(y) ≤ 3y^{9/5}e^{14y/5} (`H0_bound`, `H1_bound`). If 2k ≤ σ then ∫_0^∞y^se^{ky}e^{−σy}dy ≤ 2^{s+1}Γ(s+1)σ^{−(s+1)} (`laplace_bound`). Apply this with s = 4/5 and s = 9/5, for large σ. Since σ ≥ |P|/√2, the errors are O(|P|^{−9/5}) and O(|P|^{−14/5}), and ∫_0^∞e^{−Py}y^{−1/5}dy = Γ(4/5)P^{−4/5}.

*τ ≥ σ.* Now τ ≥ |P|/√2. Use the rectangle of Lemma 2.2. For N_B, that lemma gives N_B = M + R + ε with |ε| ≤ Cτ^{−13/5} + Cτ^{−14/5} + (bounded factor)·e^{−πτ/2}; here 1/(σ−9/10) ≤ 10. The mean value theorem gives |M(P) − Γ(4/5)P^{−4/5}| ≤ Γ(4/5)τ^{−9/5} (`M_shift`), and |R(P)| ≤ (αc)^{−1}e^{−πτ/18} (`R_bound`). For N_A the same rectangle, without any subtraction, gives (`N_A_contour`)

  |N_A(P)| ≤ Γ(14/5)τ^{−14/5} + e^{−πτ/2} + 2π|Res|, |Res| ≤ Ce^{−πτ/18} (`resA_bound`).

Exponentials are bounded by powers of τ (`exp_decay`). ∎

**Choice of γ and δ** (`Kernels/Line.lean`). By Lemma 3.1, |N_B(P)| ≥ (Γ(4/5)/2)|P|^{−4/5} for large |P| in Re P ≥ 1 (`N_B_lower`). If N_B had infinitely many zeros in Re P ≥ 1, they would have an accumulation point, N_B would vanish identically, and this would contradict Lemma 1.3 at s = 1. So **N_B has only finitely many zeros in Re P ≥ 1** (`N_B_zeros_finite`). Fix δ ∈ (0,1/2) such that, with

  γ = 3/2 − δ ∈ (1,3/2),

N_B has no zero on the line Re P = γ (`exists_line`). Such a δ is called admissible (`Admissible`). Nothing else is required of it. Note β < 1 < γ < 3/2 < Re z.

**Corollary 3.2** (`corollary_3_2`). On Re P = γ let K = N_A/N_B. Then |N_B(P)| ≥ C^{−1}|P|^{−β} and |K(P)| ≤ C|P|^{−2}.

*Proof.* This holds for large |P| by Lemma 3.1, and on the rest of the line by compactness, continuity and N_B ≠ 0. ∎

---

## 4. The spaces X and Y

### 4.1 The space X

In Lean X is a space of coordinates (`AIM397/Interface.lean`):

  X = ℝ × L²(0,1), x = (p(0), g), standing for the function p(t) = p(0) + ∫_0^t s^{−δ}g(s)ds  (`toFun`),

with norm the larger of |p(0)| and ‖g‖_2. Since δ < 1/2, s^{−δ} ∈ L²(0,1), so p is absolutely continuous on [0,1] and g = t^δp′. These functions are exactly the absolutely continuous p on [0,1] with t^δp′ ∈ L²(0,1) (`mem_X_iff`), and the function determines (p(0), g) (`toFun_injective`). X is complete. By Cauchy–Schwarz

  ‖p‖_∞ ≤ K‖p‖_X, |p(t) − p(0)| ≤ Ct^{1/2−δ}‖p‖_X.  (4.1)

The first bound is `toFun_le` in `S9/Main.lean`. For the second, `toFun_sub_bound` states only a constant depending on p; its proof takes that constant to be (1−2δ)^{−1/2}‖g‖_2, which gives (4.1).

We write p both for x and for its function.

**Lemma 4.2** (`powers_mem`, `poly_dense` in `BridgeS4/Powers.lean`). For a complex power, Re t^{P−1} and Im t^{P−1} belong to X if Re P > γ. The real polynomials are dense in X.

*Proof.* The derivative of t^{P−1} is O(t^{Re P−2}), and t^{δ+Re P−2} ∈ L² if Re P > 3/2−δ = γ. For density, Lean works in ordinary L²(0,1) in three steps. Approximate g by a bounded continuous ψ. Then s^{−δ}ψ ∈ L², so approximate it by a bounded continuous χ. Then approximate χ uniformly on [0,1] by a polynomial R. As s^δ ≤ 1, s^δR is close to g in L², so the polynomial p(0)+∫_0^tR is close to p in X. ∎

(Lemma 4.1 and the logarithmic coordinates of the earlier text are not in Lean and have been removed. The numbering is kept.)

### 4.2 T_B is bounded on X

(`exists_TB` in `BridgeS4/TBounded.lean`.) Differentiating T_Bp under the integral gives, in coordinates,

  T_B(p(0), g) = (N_B(1)p(0), Sg), (Sg)(t) = ∫_0^∞ b(r)(1+r)^{δ−2}g(t/(1+r))dr.  (4.2)

Lean proves this in integrated form (`SS_primitive`). Since (1+r)^{δ−2}‖g(·/(1+r))‖_2 ≤ (1+r)^{δ−3/2}‖g‖_2 ≤ ‖g‖_2, we get ‖Sg‖_2 ≤ (∫b)‖g‖_2 (`SS_sq`). So **T_B : X → X is bounded.**

### 4.3 Y

Let Y = X/ker T_B with the quotient norm (`Y`). The class of s stands for the function T_Bs (`Yfun`), and this is injective (`Yfun_injective`). So Y is a Banach space that can be read as the function space T_B(X). Convergence in Y implies uniform convergence of the functions.

**Lemma 4.3** (`Sec4`). ker T_B is finite-dimensional, and dim ker T_B ≥ 2.

*Proof.* *Lower bound* (`two_le_finrank`). Let z be the zero from Proposition 2.1. Since Re z > γ, Lemma 4.2 puts φ_1 = Re t^{z−1} and φ_2 = Im t^{z−1} in X. By (1.3), T_Bt^{z−1} = 0, and T_B is real. So φ_1, φ_2 ∈ ker T_B. At t = 1 they are 1 and 0. At t = e^{−π/(2Im z)} φ_1 vanishes and φ_2 does not. So they are linearly independent.

*Finiteness* (`ker_finite` in `BridgeS4/Finite.lean`). This argument uses no analytic function theory in a half-plane and gives no explicit bound for the dimension.

1. *An equation on the half-line.* Let f ∈ ker T_B. At v = 0, N_B(1)f(0) = 0, so f(0) = 0. Put q(u) = f(e^{−u}) and k(y) = b(e^y−1). Then ∫_0^∞k(y)q(x+y)dy = 0 for x > 0 (`kk_ker`), and q(u) = O(e^{−(1/2−δ)u}) by (4.1).

2. *Removing the singularity of k.* Let j(z) = e^{−z}(1−e^{−z})^{−4/5} and

    ℓ(y) = ∫_0^y j(z)k(y−z)dz = ∫_0^1(1−s)^{−4/5}s^{−1/5}e^{−y/5}/d(s(e^y−1)) ds for y > 0  (`ell_eq_conv`).

  (ℓ is a function here, not the number of Section 2.) At y = 0 the first integral is 0, so ℓ(0) is defined by the second. Then ℓ(0) > 0 (`ell_zero_pos`), and ℓ and ℓ′ are bounded. The estimates for ℓ and ℓ′ are in `BridgeS4/Ell.lean`, not transcribed. Integrating step 1 against j gives ∫_0^∞ℓ(y)q(x+y)dy = 0. With Q(x) = ∫_x^∞q, integration by parts gives (`Q_eq`)

    ℓ(0)Q(x) + ∫_0^∞ℓ′(y)Q(x+y)dy = 0, x > 0.

3. *The symbol.* For Re s > 0 (`symbol_eq`),

    ℓ(0) + ∫_0^∞ℓ′(u)e^{−su}du = s·B(s+1,1/5)·N_B(s+1),

  where B(·,·) is Euler's beta function, the Laplace transform of j, which has no zeros (`beta_ne`).

4. *A shift.* Choose 0 < κ′ < 1/2−δ such that N_B has no zero on Re P = 1+κ′. This is possible because the zeros are finite in number. Put H(x) = e^{κ′x}Q(x), which still decays exponentially (`Hf_expBd`), and m(y) = e^{−κ′y}ℓ′(y). Then ℓ(0)H(x) + ∫_0^∞m(y)H(x+y)dy = 0 for x > 0 (`Hf_eq`). The symbol of this operator is the function of step 3 on Re s = κ′. It has no zero (`symb_ne`) and tends to ℓ(0) at infinity by the Riemann–Lebesgue lemma. So its modulus is at least some κ_0 > 0 (`symb_lower`).

5. *An inequality* (`half_line` in `BridgeS4/Fourier.lean`). Extend H by 0 to x < 0. The function ℓ(0)H + ∫_0^∞m(y)H(·+y)dy vanishes for x > 0, and at x = −z < 0 it equals ∫_0^∞m(t+z)H(t)dt. By Plancherel,

    κ_0²‖H‖_2² ≤ ∫_0^∞(∫_0^∞m(t+z)H(t)dt)²dz.

6. *Counting* (`card_le`). The set of functions H is a real vector space. If H_1,…,H_n in it are orthonormal, sum step 5 over i. Bessel's inequality gives

    nκ_0² ≤ ∫_0^∞‖m(·+z)‖²_{L²(0,∞)}dz < ∞,

  because m decays exponentially. So n is bounded, and the space is finite-dimensional by Gram–Schmidt (`finite_of_orthonormal`). The map f ↦ H is linear and injective (`Hf_inj`), so ker T_B is finite-dimensional. ∎

---

## 5. The equation Φ(p) = 0

### 5.1 The cut measures

The result of this section is `sec5` (`S56/Sec5.lean`), stated for continuous p with |p| ≤ M on [0,1]. Let m = ∫_0^1p, λ = −ρ^α and ρ > 0. Insert (1.2) in (1.1). The powers of ρ combine to ρ^{n(1−α)−1} = ρ^{−α−(n−1)β}. Since Σl_i = 1, we may multiply by e^{−ρ} = ∏e^{−ρl_i}. For S ⊂ {0,…,n} let S be the set of indices where −A or −B is chosen in (1.2) (`Ker.expand`). Put a_i = a for i < n and a_n = b (`cutKer`), and k = |S|. As e^{−ρl}A(ρl) = c∫e^{−ρl(1+r)}a(r)dr, and likewise for B,

  e^{−ρ}ρ^αf_n(−ρ^α) = ρ^{−(n−1)β}[ m^n/(n!α^{n+1}) + ∫_{[0,∞)}e^{−ρv}dμ_n(v) ],  (5.1)

  μ_n = Σ_{S≠∅}(−1)^kα^{−(n+1−k)}μ_{n,S},

where μ_{n,S} is the image of the finite signed measure c^k∏_{h=1}^np(x_h)dl∏_{i∈S}a_i(r_i)dr_i under

  v = Σ_{i∈S}l_i(1+r_i).

The term S = ∅ equals α^{−(n+1)}∫_{Σ_n}∏p(x_h)dl = α^{−(n+1)}m^n/n! (`integral_gfun`). In Lean μ_n is a difference of two finite positive measures on [0,∞), `muP` − `muN`, and (5.1) is `Ker.laplace` with `fTerm_eq`. By Lemma 1.2 each μ_{n,S} has total variation at most α^{−k}M^n/n!, so (`mu_mass`)

  ‖μ_n‖ ≤ 2^{n+1}M^n/n!.  (5.2)

**Lemma 5.1 (support and density).** Let n ≥ 1.
1. If S = {0,…,n}, then μ_{n,S} is supported on [1,∞) (`V_univ`).
2. If S is nonempty and proper, put j = n+1−k ≥ 1. On [0,1), μ_{n,S} is absolutely continuous with density

  D_{n,S}(v) = c^kv^{k−1}∫∫∫(1−vΛ)^{j−1}∏_{h=1}^np(x_h(v)) dθdφ∏_{i∈S}a_i(r_i)dr_i/(1+r_i).  (5.3)

Here θ = (θ_i)_{i∈S} and φ = (φ_i)_{i∉S} range over the unit simplices {θ_i ≥ 0, Σθ_i = 1} and {φ_i ≥ 0, Σφ_i = 1} (a point of mass 1 if k = 1, respectively j = 1). Further Λ = Σ_{i∈S}θ_i/(1+r_i) ≤ 1, and x_h(v) = Σ_{i≥h}l_i(v) with

  l_i(v) = vθ_i/(1+r_i) (i ∈ S), l_i(v) = (1−vΛ)φ_i (i ∉ S).

(`Dens`, `Lam`, `cutLen`.) In particular μ_n restricted to [0,1) has no atom at 0. Lean does not state this separately; it is part of the density statement on [0,1).

*Proof.* (1) Then v ≥ Σ_{all i}l_i = 1. (2) Fix (r_i)_{i∈S}, all positive. The substitution is l ↦ (v,θ,φ) with θ_i = l_i(1+r_i)/v and φ_i = l_i/(1−vΛ). Lean does it in three steps (`S56/Polar.lean`, `S56/Split.lean`).
- A nonnegative orthant with coordinates in S is a cone over the simplex: dl = t^{|S|−1}dt ⊗ dθ (`lintegral_cone`). Doing this for S and for its complement splits the simplex Σ_n (`lintegral_cone_union`).
- The cut coordinates are rescaled by 1+r_i. This gives the factor ∏_S(1+r_i)^{−1}.
- A substitution in the plane, (t,u) = (sv, s(1−vΛ)), produces v^{k−1}(1−vΛ)^{j−1}dv (`lintegral_plane`).

The combined formula is `lintegral_simplex_split`. For 0 ≤ v < 1 the constraint vΛ < 1 holds automatically. Passing from this formula to signed p and to (5.3) is `Ker.joint` and `Ker.density`; the measurability work there is not transcribed. ∎

### 5.2 Definition of Φ

For n ≥ 1 let E_n(p) be −(α/c) times the density of μ_n on (0,1) (`E`, `density_sum`). By Lemma 5.1,

  E_n(p) = −(α/c)Σ_{S≠∅, S proper}(−1)^kα^{−(n+1−k)}D_{n,S}.  (5.4)

For n = 1: S = {1} gives D = cT_Bp, since x_1 = l_1 = v/(1+r). S = {0} gives D = cT_AJp, since x_1 = 1−v/(1+r). Both have coefficient −1/α. Hence

  E_1(p) = Lp, L := T_B + T_AJ (`Lfun`).

Let I^κ be the Riemann–Liouville integral, I^κD(v) = (1/Γ(κ))∫_0^v(v−s)^{κ−1}D(s)ds for κ > 0 (`RL`). Define (`PhiFun`, `PhiTerm`)

  **Φ(p) = Lp + Σ_{n≥2}I^{(n−1)β}E_n(p).**  (5.5)

---

## 6. Φ is a C¹ map from a ball of X into Y

### 6.1 Dilation operators

For a finite measure μ on [0,∞) and f ∈ L²(0,1) put (`Dil` in `S56/Solve.lean`)

  (D_μf)(t) = ∫f(te^{−y})e^{−y/2}dμ(y), sym μ(ξ) = ∫e^{2πiyξ}dμ(y).

In the variable x = −log t, with f(t)t^{1/2} as the function of x, D_μ is an average over forward shifts, so it is bounded on L²(0,1) and its symbol is sym μ.

**Solving lemma** (`exists_solve01`, from `exists_solve` in `S56/Fourier.lean`). Suppose sym μ has no zero and |sym ν| ≤ C|sym μ|. Then there is a bounded operator R on L²(0,1) with D_μR = D_ν.

*Proof.* Extend f by zero to x < 0, multiply its Fourier transform by the bounded quotient sym ν/sym μ, transform back, restrict to x > 0 and take the real part. As D_μ and D_ν are forward (their values at x > 0 use the function only on (0,∞)), the restriction does no harm: D_μRf = D_νf on x > 0. Nothing is needed about the direction of support of the quotient. ∎

Let μ_a, μ_b be the images of a(r)(1+r)^{−(3/2−δ)}dr and b(r)(1+r)^{−(3/2−δ)}dr under y = log(1+r) (`mker`). Their symbols are N_A(P) and N_B(P) at P = γ−2πiξ (`sym_mk_a`, `sym_mk_b`). The following identity (`star`) links them to X. If F(t) = ∫_0^ts^{−δ}g(s)ds, then

  ∫F(ve^{−y})e^{(1/2−δ)y}dμ(y) = ∫_0^vs^{−δ}(D_μg)(s)ds.  (6.1)

For μ = μ_b this says that T_B(0,g) = (0,D_{μ_b}g).

**Lemma 6.1** (`lemma61`). There is a bounded operator A_0 : X → X with T_AJ = T_BA_0. So L = T_B(I+A_0), and L maps X boundedly into Y: Lp is the class of (I+A_0)p (`exists_L`, `RepL`).

*Proof.* Put (Qp)(t) = t^{δ−1}(p(1−t)−p(1)). By Cauchy–Schwarz |p(1−t)−p(1)| ≤ (1−2δ)^{−1/2}t^{1/2}‖p‖_X (`norm_evL_sub`), so |Qp| ≤ Ct^{δ−1/2}‖p‖_X, and Q : X → L²(0,1) is bounded (`exists_Q`). Let μ_E = e^{−(1/2−δ)y}dy. Its symbol is 1/(P−1) (`sym_mE`), and ∫_0^ts^{−δ}g = t^{1−δ}(D_{μ_E}g)(t). Hence

  T_B(0,g)(v) = v^{1−δ}(D_{μ_b*μ_E}g)(v) (`TB_conv`), T_A(Jp − p(1))(v) = v^{1−δ}(D_{μ_a}Qp)(v) (`TA_conv`), both for almost every v ∈ (0,1).

By Corollary 3.2, |N_A(P)| ≤ C|N_B(P)|/|P−1| on the line. The solving lemma gives a bounded g = RQp with D_{μ_b*μ_E}g = D_{μ_a}Qp. Put

  A_0p = ((N_A(1)/N_B(1))p(1), RQp).

On constants T_B and T_A act as N_B(1) and N_A(1). So T_BA_0p = T_AJp almost everywhere, and everywhere by continuity (`TA_cont`). ∎

**Lemma 6.2** (`lemma62`, in the form `HasR`). There is a bounded operator R on X with I^β = T_BR.

*Proof.* The function t^βp(t) vanishes at 0 and has derivative t^{−δ}Gp with

  Gp = βt^{β+δ−1}p + t^βg ∈ L²(0,1) (`exists_G`, `toFun_G`).

Here t^{β+δ−1} ∈ L² because 2(β+δ−1) > −1. Substituting s = ve^{−y} (`RL_eq`),

  (I^βp)(v) = ∫(t^βp)(ve^{−y})e^{(1/2−δ)y}dμ_β(y), μ_β = (1−e^{−y})^{β−1}e^{−(γ−β)y}dy/Γ(β).

By (6.1), I^βp = ∫_0^vs^{−δ}D_{μ_β}Gp. The density of μ_β is positive and decreasing. For such a density ϕ, the half-period estimate |∫ϕ(y)e^{iωy}dy| ≤ ∫_0^{π/|ω|}ϕ for ω ≠ 0 (`half_period`) and ϕ(y) ≤ y^{β−1} up to a constant (`phi_symbol`) give |sym μ_β| ≤ C|P|^{−β} for |2πξ| > 1. For |2πξ| ≤ 1, |P| is bounded and the total mass of μ_β is a sufficient bound (`sym_mβ_le`). This is at most C|N_B(P)| by Corollary 3.2. The solving lemma gives R_2 with D_{μ_b}R_2 = D_{μ_β}. Put Rp = (0, R_2Gp). ∎

**Higher powers** (`RL_RL'`, `HasR.pow`). The semigroup law I^κI^{κ′} = I^{κ+κ′}, from the beta integral, gives I^{(m+1)β} = (T_BR)^{m+1} = T_B·R(T_BR)^m for m ≥ 0. So I^{(m+1)β} maps X into Y with norm at most C^{m+1}. (The earlier text had a uniform bound, Lemma 6.3. Lean does not prove or need one; geometric growth is enough.)

**Proposition 6.4** (`Ker.exists_EX`, `CE`, `CE_le`). For n ≥ 2, E_n is the restriction to the diagonal of a bounded n-linear map X^n → X with norm at most

  (α/c)·2^{n+1}·4(n+1)³A^{n+1}K^n ≤ C^n, A = 1+∫a+∫b, K from (4.1).

*Proof.* Allow different functions p_1,…,p_n ∈ X in the slots of (5.3). Fix a nonempty proper S. The coefficients in (5.4) are at most α/c, and there are at most 2^{n+1} sets S.

*Geometry.* For 0 ≤ v ≤ 1 each x_h(v) lies in [0,1] and is affine in v, with slope in [−1,1].

*The integrand is an element of X* (`Good.exists_X`). Fix almost any parameter ζ = (θ,φ,r). We claim that v ↦ v^{k−1}(1−vΛ)^{j−1}∏_hp_h(x_h(v)) belongs to X with norm at most 2(n+1)ω(ζ)K^n∏‖p_h‖_X, where ω(ζ) ≥ 1 satisfies

  (v/x_h(v))^δ ≤ ω(ζ) for all v ∈ (0,1) and all h.

Lean uses rules for products and for composition with affine maps (`InX.mul`, `InX.prod`, `InX.comp_affine`). The composition rule is the essential one. If the slope is 0, the composition is constant and there is nothing to do. Otherwise, with g_h = x^δp_h′ and slope x_h′,

  v^δ|p_h′(x_h)x_h′| = (v/x_h)^δ|g_h(x_h(v))||x_h′|,

and the L²(dv) norm of |g_h(x_h(v))||x_h′| is at most |x_h′|^{1/2}‖g_h‖_2 ≤ ‖p_h‖_X.

*The majorant ω* (`om`, `om_bound`). In all cases x_h ≥ l_n, because h ≤ n.

- **Case n ∈ S (the last length is cut).** l_n = vθ_n/(1+r_n), so (v/x_h)^δ ≤ θ_n^{−δ}(1+r_n)^δ.
- **Case n ∉ S (the last length is not cut).** l_n = (1−vΛ)φ_n ≥ (1−Λ)φ_n and v ≤ 1. The danger is Λ → 1. Since Σ_Sθ_i = 1, 1−Λ = Σ_{i∈S}θ_ir_i/(1+r_i). Some i ∈ S has θ_i ≥ 1/k, so 1−Λ ≥ k^{−1}r_i/(1+r_i) for that i. Hence (v/x_h)^δ ≤ φ_n^{−δ}k^δ((1+r_i)/r_i)^δ, with k^δ ≤ n+1.

Lean covers both cases by one product:

  ω = (n+1)·u^{−δ}·∏_{i∈S}w_i(r_i), u = θ_n if n ∈ S and u = φ_n if n ∉ S,
  w_n(r) = (1+r)^δ, w_i(r) = ((1+r)/r)^δ for i < n.

*Its integral* (`lintegral_om`). ∫ω ≤ 2(n+1)²A^{n+1} over all parameters. Indeed the simplex integral of u^{−δ} is at most 2(n+1) (`lintegral_simplex_sing`). Each r-integral is at most A (`cut_ww_le`): b(r)(1+r)^{δ−1} ≤ b(r), and **every cut factor with i < n is of type a**, for which a(r)((1+r)/r)^δ/(1+r) ≤ a(r)+b(r), because a = r²b.

*Integration.* So the integrand is an X-valued function of ζ with integrable norm. Its Bochner integral in X (`DX`, `integrable_Psi`) is D_{n,S}, multilinear in the p_h, with norm at most 4(n+1)³A^{n+1}K^n∏‖p_h‖_X (c^k ≤ 1). The measurability of this X-valued function is `aemeasurable_X`, not transcribed. ∎

**Corollary 6.5** (`Ker.series`; both parts together are `Sec6`). There is r_0 > 0 such that for ‖p‖_X < r_0 the series (5.5) converges uniformly on (0,1), dominated by a summable sequence. It defines a C¹ map Φ : {‖p‖_X < r_0} → Y with Φ(0) = 0 and DΦ(0) = L.

*Proof.* For n ≥ 2, I^{(n−1)β}E_n is the class in Y of R(T_BR)^{n−2}E_n(p). By Lemma 6.2 and Proposition 6.4 its norm is at most C·C^n‖p‖_X^n, and the same bound holds for the n-linear map. A power series with such bounds converges in a ball and is C¹ there. Convergence in Y implies uniform convergence of the functions. The linear part is Lemma 6.1. ∎

---

## 7. L is Fredholm of index dim ker T_B

The proof approximates A_0 in norm by operators of finite rank. For this Lean uses an explicit formula for an operator A_0 with T_BA_0 = T_AJ, built afresh in `S78/`. The induced map L into Y does not depend on the choice of A_0 (`RepL.unique`).

**Proposition 7.1** (`exists_Azero`, `approx_Azero`). There is a bounded A_0 : X → X with T_BA_0 = T_AJ that is a norm limit of finite-rank operators.

*Proof.* *An L² function* (`Kl_facts`, `ell`). On the line P = γ+2πiξ, K = N_A/N_B is integrable and (P−1)K is in L²(dξ), both by |K| ≤ C|P|^{−2}. Let ℓ ∈ L²(ℝ) be the inverse Fourier transform of ξ ↦ (P−1)K(P). (Again a new use of the letter ℓ.) For 0 < s < 1 put λ_s(t) = t^{−1/2}Re ℓ(log t − log s). Then ‖λ_s‖_{L²(0,1)} ≤ ‖ℓ‖_2 (`norm_lam_le`), and s ↦ λ_s is continuous into L²(0,1) (`continuousOn_lam`).

*The operator* (`Azero`). Put

  A_0p = ((N_A(1)/N_B(1))p(1), 0) + ∫_0^1 s^{δ−3/2}(p(1−s)−p(1))·(0,λ_s)ds.  (7.1)

For each s the integrand is an operator of rank at most one in p. As |p(1−s)−p(1)| ≤ (1−2δ)^{−1/2}s^{1/2}‖p‖_X (`norm_ev_one_sub`), its norm is at most Cs^{δ−1}, which is integrable on (0,1) (`rankOne_integrable`). So the integral converges in operator norm. A Bochner integral of finite-rank operators is a norm limit of finite-rank operators (`approx_Azero`).

*T_BA_0 = T_AJ* (`T_Azero`).
- At v = 0 the identity is checked directly from the values at 0. Below, all arguments of logarithms are positive.
- By Parseval the function in X with coordinates (0,λ_s) is t ↦ s^{1/2−δ}Re∫K(P)e^{(P−1)(log t−log s)}dξ (`toFun_ell`).
- Apply T_B under the integral. As N_BK = N_A, Mellin inversion ∫N_A(P)e^{(P−1)τ}dξ = a(e^τ−1) for τ > 0, and 0 for τ ≤ 0 (`inversion`), gives (`TB_lam`)

    T_B(0,λ_s)(v) = s^{1/2−δ}a(v/s−1) for s < v, and 0 for s ≥ v.

- Therefore T_BA_0p(v) = N_A(1)p(1) + ∫_0^v(p(1−s)−p(1))a(v/s−1)ds/s. With s = v/(1+r) this is ∫_0^∞p(1−v/(1+r))a(r)dr/(1+r) = (T_AJp)(v). ∎

**Corollary 7.2** (`sec7`, from `fredholm_comp`). L : X → Y is Fredholm, with index L = dim ker T_B.

*Proof.* Let π : X → Y be the quotient map, which is onto with kernel ker T_B of finite dimension (Lemma 4.3). So L = π(I+A_0). Choose F of finite rank with ‖A_0−F‖ < 1. Then e = I+(A_0−F) is invertible by the Neumann series, and I+A_0 = e(I+e^{−1}F). For I+(finite rank), `index_one_add` proves the algebraic facts: finite-dimensional kernel and cokernel, and index 0. The same then holds for I+A_0. `fredholm_comp` gets the topological Fredholm property of the composition with π from a quasi-inverse. Composition with π adds dim ker T_B to the index. ∎

Only |K(P)| ≤ C|P|^{−2} on the chosen line was used. No smallness of K and no zero count is needed.

---

## 8. L is onto, with dim ker L ≥ 2

**Lemma 8.1** (`sec8` in `S78/Dense.lean`). L has dense range in Y.

*Proof.* Let [t^j] be the class of t^j ∈ X in Y, whose function is T_Bt^j = N_B(j+1)t^j. By (1.3), T_AJt^j = Σ_{i≤j}binom(j,i)(−1)^iN_A(i+1)t^i. So

  L t^j = [t^j] + Σ_{i=0}^j(−1)^ibinom(j,i)(N_A(i+1)/N_B(i+1))[t^i].

The coefficient of [t^j] is 1+(−1)^jN_A(j+1)/N_B(j+1), which is positive by Lemma 1.3. By strong induction on j every [t^j] lies in the range of L. So the range contains the classes of all real polynomials. These are dense in Y, because polynomials are dense in X (Lemma 4.2) and X → Y is continuous and onto. ∎

**Proposition 8.2** (`prop_8_2`). L : X → Y is onto, and N := ker L satisfies dim N = dim ker T_B ≥ 2.

*Proof.* A Fredholm operator has closed range, and the range is dense by Lemma 8.1. So L is onto and dim N = index L = dim ker T_B. Use Lemma 4.3. ∎

The functions Re t^{z−1}, Im t^{z−1} need not lie in N. Only the dimension is transferred.

---

## 9. Small solutions of Φ(p) = 0 satisfy Δ_p = Δ_0

**Proposition 9.1** (`sec9` in `S9/`). There is ε_0 > 0 such that ‖p‖_X < ε_0 and Φ(p) = 0 on (0,1) imply Δ_p ≡ Δ_0.

Let m = ∫_0^1p and |p| ≤ M. For n ≥ 0 put (`co`)

  a_n = m^{n+1}/((n+1)!α^{n+1}), so a_0 = m/α.

Constants C in this section may depend on p but **not on n, λ or ρ**.

### 9.1 Decay of e on the positive axis

Write e_λ and w_λ for the kernels e and w.

**Lemma 9.2** (`e_decay` in `S9/Decay.lean`). |e_1(t)| ≤ C/(1+t²) for t ≥ 0.

*Proof.* By Lemma 1.2, x^{α−1}E_{α,α}(x^α) = e^x/α − A(x) for x > 0. Continue both sides analytically to x = te^{iϑ}, |ϑ| < 0.57π. The left side is given by its series. In A the ray of integration is turned by the angle −(3/20)ϑ, so that the integral still converges and d stays away from 0 (`KK`, `II`). The two sides agree on ϑ = 0 (`II_real`), hence everywhere by the identity theorem (`continued`).

The denominator is controlled as follows (`den_lower`): if Re W ≥ k|W| with k > cos 36°, then |W²−GW+1| ≥ (k−cos 36°)(1+|W|²). Here W has angle at most (9/5)(3/20)·0.57π = 0.27·0.57π, less than π/5.

Now take ϑ = 5π/9 = 100°. Then x^α = −t^α, so the left side is e_1(t) up to a factor of modulus 1. The term e^x/α has modulus e^{t cos 100°}/α and decays exponentially. The turned integral is at most C∫a, and t² times it is at most C∫b, because a = r²b and u²e^{−u} is bounded. ∎

**Lemma 9.3** (`S9/`). Let λ = σ^α → +∞.
1. λ∫_0^1|e_λ| ≤ L_1, a constant (`e_L1`), and λ∫_0^1h(t)e_λ(t)dt → h(0) for continuous h (`e_delta`).
2. w_λ → 0 uniformly on [0,1] (`w_one`, `w_uniform`).
3. λ(Δ_p(λ)−Δ_0(λ)) → 0 (`char_limit`).

*Proof.* (1) By scaling λe_λ(t) = σe_1(σt) (`e_scale`). So λ∫_0^1|e_λ| ≤ ∫_0^∞|e_1| < ∞ by Lemma 9.2, and the family concentrates at 0. Its total mass ∫_0^∞e_1 is 1 (`e_total`), which follows from the resolvent identities at x = 1 and the decay. (2) w_λ(1) = 1 − λ∫_0^1(1−t)e_λ(t)dt → 0 by (1). By scaling w_λ(y) = y·w_{λy^α}(1) (`w_scale`), which gives uniformity. (3) Let u solve u = w_λ + e_λ*(pu). By (1) the kernel has mass at most ML_1/λ, so sup|u| ≤ 2sup|w_λ| for large λ. As Δ_0(λ) = w_λ(1), λ|Δ_p−Δ_0| = λ|(e_λ*(pu))(1)| ≤ L_1M sup|u| → 0. ∎

### 9.2 The negative axis

**Lemma 9.4** (`neg_axis`). Let p be continuous on [0,1] with Φ(p) = 0 on (0,1). For ρ ≥ 1,

  |e^{−ρ}ρ^α(Δ_p−Δ_0)(−ρ^α) − (1/α)Σ_{n≥0}a_nρ^{−nβ}| ≤ Ce^{−ρ}.  (9.1)

*Proof.* Sum (5.1) over n ≥ 1. The terms m^n/(n!α^{n+1}) give the sum on the left, with n replaced by n+1. It remains to bound

  Σ_{n≥1}ρ^{−(n−1)β}∫_{[0,∞)}e^{−ρv}dμ_n(v).

1. *The part of μ_n on [1,∞)* gives at most e^{−ρ}‖μ_n‖, summable by (5.2) (`mu_laplace`).
2. *The part on [0,1)* is −(c/α)E_n(p)dv by Lemma 5.1, with (c/α)∫_0^1|E_n| ≤ 2^{n+1}M^n/n! (`mu_L1`). Extend E_n by 0 to v ≥ 1. For κ = (n−1)β > 0, ρ^{−κ}∫_0^1e^{−ρv}E_ndv = ∫_0^∞e^{−ρv}(I^κE_n)(v)dv (`RL_laplace`).
3. *The tail.* Since e^{−ρv} ≤ e^{1−ρ}e^{−v} for v ≥ 1, the part of the last integral over v ≥ 1 is at most e^{1−ρ}∫_0^∞e^{−v}I^κ|E_n|dv ≤ e^{1−ρ}∫_0^1|E_n| (`RL_tail`). **There is no loss in n** from the fractional integration.
4. *The main part* is −(c/α)Σ_{n≥1}∫_0^1e^{−ρv}(I^{(n−1)β}E_n)(v)dv, with E_1 itself for n = 1. By the bounds of step 2 the sum converges absolutely in L¹(0,1). By (5.5) its sum is Φ(p) = 0. So this part vanishes (`sum_zero`).

The total error for each n is at most (1+e)e^{−ρ}2^{n+1}M^n/n! (`term_bound`), which is summable. ∎

### 9.3 A comparison function

Put (`Kf`, `GG`)

  k(u) = Σ_{n≥0}a_nu^{nβ}/Γ(1+nβ), 𝒢(λ) = ∫_0^1k(u)e_λ(1−u)du.  (9.2)

k is continuous on [0,1], and 𝒢 is entire. It has three properties.

- *Growth* (`GG_growth`). |𝒢(λ)| ≤ Ce^σ for σ = |λ|^{1/α} ≥ 1, by (9.4) below.
- *Positive axis* (`GG_limit`). λ𝒢(λ) → k(1) as λ → +∞, by Lemma 9.3(1).
- *Negative axis* (`GG_neg`). For ρ ≥ 1,

    |e^{−ρ}ρ^α𝒢(−ρ^α) − (1/α)Σ_{n≥0}a_nρ^{−nβ}| ≤ Cρe^{−ρ}.  (9.3)

  Indeed (1.2) gives e_λ(1−u) = ρ^{1−α}[e^{ρ(1−u)}/α − A(ρ(1−u))]. The first part contributes (ρ/α)∫_0^1k(u)e^{−ρu}du, and ρ∫_0^∞u^{nβ}e^{−ρu}du/Γ(1+nβ) = ρ^{−nβ} (`rpow_laplace`, `Kf_laplace`). The tail u ≥ 1 and the bounded function A cost at most Cρe^{−ρ}.

### 9.4 Growth and conclusion

*Growth of Δ_p* (`e_growth`, `w_growth`, `char_growth`). Let σ = |λ|^{1/α} ≥ 1. The Mittag-Leffler coefficients are positive, so for 0 ≤ y ≤ 1, by (1.2) with ρ = σ and A, B ≥ 0,

  |e_λ(y)| ≤ e^{σy}, |w_λ(y)| ≤ e^{σy}.  (9.4)

Let u solve u = w_λ+e_λ*(pu), and let S be the maximum of e^{−(σ+2M)y}|u(y)|. Then S ≤ 1 + M∫_0^∞e^{−2Mt}dt·S = 1+S/2 (for M > 0), so S ≤ 2 and

  |Δ_p(λ)| ≤ 2e^{2M}e^σ, where M ≥ 1 and M ≥ sup|p|.  (9.5)

*The difference is constant.* Let g = Δ_p − Δ_0 − 𝒢, an entire function with |g(λ)| ≤ Ce^{|λ|^{5/9}} for |λ| ≥ 1. Subtracting (9.3) from (9.1), the main terms cancel exactly:

  g(−ρ^α) = O(ρ^{1−α}) = O(ρ^{−4/5}) → 0, ρ → ∞.

By Lemma 9.3(3) and `GG_limit`, λg(λ) → −k(1), so g(λ) → 0 as λ → +∞. Thus g is bounded on the real axis. Put h(z) = g(z²) (`entire_const`). It is bounded on the real and the imaginary axis, and |h(z)| ≤ Ce^{|z|^{10/9}} for |z| ≥ 1. As 10/9 < 2, the Phragmén–Lindelöf theorem in each of the four quadrants shows that h is bounded. By Liouville's theorem h, and so g, is constant. Since g(λ) → 0, **g ≡ 0**. Now λg(λ) → −k(1) forces k(1) = 0.

*Small mean* (`small_mean`). Γ ≥ c_0 > 0 on [1,∞) (`gamma_lower`). If |m| ≤ 1, then k(1) = 0 gives

  |m|/α = |a_0| ≤ c_0^{−1}Σ_{n≥1}|a_n| ≤ c_0^{−1}e|m|².

So |m| < η := min(1, c_0/(αe)) forces m = 0. Then all a_n = 0, k = 0, 𝒢 = 0, and Δ_p = Δ_0 (`compare`). Since |m| ≤ ‖p‖_∞ ≤ K‖p‖_X, ε_0 = η/K has the required property. ∎

---

## 10. Proof of the Theorem

(`exists_small_zero`, `theorem_M_of_sections` in `AIM397/Assembly.lean`; `theorem_M` in `AIM397/Final.lean`.)

By Proposition 8.2 the derivative L = DΦ(0) is onto. Its kernel N = ker L is finite-dimensional, because L is Fredholm, so N has a closed complement in X. By Corollary 6.5 Φ is C¹ near 0 with Φ(0) = 0. The implicit function theorem in Banach spaces gives a map ψ from a neighbourhood of 0 in N to X with

  Φ(ψ(ν)) = 0, ψ(0) = 0, Dψ(0) = the inclusion N ⊂ X.

Since N ≠ 0, there are nonzero ν arbitrarily close to 0. For small ν ≠ 0 the derivative shows ψ(ν) ≠ 0, and continuity gives ‖ψ(ν)‖_X < min(r_0, ε_0). Put p = ψ(ν). Then p is real and continuous on [0,1], and it is not the zero function, because a function in X determines its coordinates (`eq_zero_of_toFun`). By Proposition 9.1, Δ_p ≡ Δ_0. ∎

Only N ≠ 0 is used here. The bound dim N ≥ 2 is what Section 8 supplies.

---

## 11. Status, limits, and where to attack

**Status.** The theorem is machine-checked in Lean. This text is the author's account of that proof. It was revised on 27 December 2026 by comparing each section with the Lean sources. Two AI reviewers then read the revision against Lean (reviews 19 and 20), and the errors they found were corrected. Those corrections have not been rechecked, and a mistake in the text would not show up in the Lean check.

**What is not transcribed here.** Lean proves these steps; the text only names them.
- The individual rational inequalities in `NonrealZero/Numerics.lean`.
- The bounds for ℓ and ℓ′ in Section 4.3 (`BridgeS4/Ell.lean`).
- The measure theory behind the change of variables in Lemma 5.1 (`S56/Polar.lean`, `S56/Split.lean`, `Ker.joint`, `Ker.density`).
- The measurability of the X-valued integrand in Proposition 6.4 (`aemeasurable_X`).

**What changed from the earlier text** (SHA-256 `92acde67…`).

| Section | Earlier text | Now, as in Lean |
|---|---|---|
| 1.2 | inverse Laplace transform | residues in a rectangle, then uniqueness of Laplace transforms |
| 2.1 | last term 5/19 + 1/τ | 5/19 + 1/(σ−9/10); the model is subtracted before the path is moved |
| 2.2 | remainder below 0.0159 on radius 3/10; 0.0216 < θ < 0.0220 | at most 0.0185 on radius 7/10; \|θ\| ≤ 0.0221 |
| 2.3 | Rouché | contraction map |
| 3 | one deformed path for all P | two regimes |
| 4 | X ≅ ℝ×H¹ in logarithmic coordinates; Hardy space and an explicit bound for dim ker T_B | coordinates in ℝ×L²; Plancherel and Bessel, no explicit bound |
| 6 | multipliers on H¹, Stirling, a uniform bound for I^κ | dilation operators on L², half-period estimate, geometric bound |
| 7 | cut-offs, Rellich, B_1² = 0, homotopy; I+sA_0 Fredholm for all real s | norm limit of finite-rank operators; only s = 1 |
| 9 | subtracted Mittag-Leffler series, contour bounds uniform in n, Δ_p−Δ_0 = O(λ^{−2}) | comparison function 𝒢, decay of e only, λ(Δ_p−Δ_0) → 0 |
| 10 | complement from Hilbert space structure | complement because N is finite-dimensional |

Claims in the middle column that have no counterpart in the right column are no longer made here.

**Standard theorems used, by name:** Fubini, dominated convergence, Cauchy–Schwarz, Weierstrass approximation, the residue theorem on rectangles, Cauchy's estimate, the identity theorem, Banach's fixed point theorem, Plancherel and Parseval, Mellin inversion, the Riemann–Lebesgue lemma, Bessel's inequality and Gram–Schmidt, the Bochner integral, Neumann series, additivity of the Fredholm index, Phragmén–Lindelöf in a quadrant, Liouville, log-convexity of Γ, the beta integral, and the C¹ implicit function theorem in Banach spaces.

**Numerical premise.** The only numerical input is Section 2. Its final comparisons are 0.0388 < 0.04359 and 0.0901 < 0.1453.

**Places to attack first,** in the author's order:
1. The Lean definitions and the statement of `theorem_M` (`AIM397/Definitions.lean`, `Challenge.lean`): do they say what the AIM page asks?
2. Whether this text describes the Lean proof correctly.
3. The transcription of the AIM statement in Section 0. See [SPEC.md](SPEC.md) for how it was read.

**What is not claimed.** There is no explicit p, no size of the neighbourhood, nothing about other α, and nothing about pairs of potentials away from 0. The value of dim N is given only as dim ker T_B, which is not computed here. No literature search was made.
