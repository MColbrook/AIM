# Independent Adversarial Review: `aim397-proofs/s7-s8`

**Verdict: PASS**

Date: 2026-12-27  
Scope: Source-only review of `research/batch3/work/aim397-proofs/s7-s8/` (`sec7`, `sec8`, `exists_Azero`, `TB_lam`, `fredholm_comp`) against the frozen boundary `research/batch3/work/aim397-boundary/`, the paper `research/batch3/work/aim397-existence-proof-20261227.md`, and the interface/assembly in `research/batch3/work/aim397-proofs/assembly/`.

---

## 1. Key Question: Is `A₀` genuinely compact (norm limit of finite rank)?

**Yes. This is mathematically true and exposes no degeneracy, junk value, or vacuous/contradictory hypothesis.**

In the paper (Lemma 6.1, `aim397-existence-proof-20261227.md:294-309`), $X = \{p \in AC[0,1] : t^\delta p' \in L^2(0,1)\}$ with $0 < \delta < 1/2$, and $A_0 p = \frac{N_A(1)}{N_B(1)} p(1) + W^{-1} G_0 S p$, where
$$(Sp)(x) = e^{(1/2-\delta)x}\bigl(p(1 - e^{-x}) - p(1)\bigr).$$
In the variable $s = e^{-x} \in (0,1)$, $p(1-s) - p(1) = -\int_{1-s}^1 u^{-\delta} g(u)\,du$ with $g(u) = u^\delta p'(u) \in L^2(0,1)$. Because $J$ reflects $t=1$ (where the weight $u^\delta$ is bounded away from $0$, giving unweighted $H^1$ / $C^{1/2}$ regularity) to $s=0$ (where the weight is $s^{\delta-1/2}$ with $\delta > 0$), Cauchy–Schwarz gives
$$|p(1-s) - p(1)| \le \left(\int_{1-s}^1 u^{-2\delta}\,du\right)^{1/2} \|g\|_{L^2} = \left(\frac{1-(1-s)^{1-2\delta}}{1-2\delta}\right)^{1/2} \|g\|_{L^2} \le (1-2\delta)^{-1/2} s^{1/2} \|g\|_{L^2}.$$
Consequently:
1. Even in the paper's factorization, $S : X \to L^2(0,\infty)$ is Hilbert–Schmidt (kernel squared-norm $\le \frac{1}{2\delta(1-2\delta)} < \infty$), so $W^{-1}G_0 S$ is already compact; the paper's $A_0 = B_1 + C_0$ split with $B_1^2 = 0$ (Proposition 7.1, `aim397-existence-proof-20261227.md:363-391`) is unnecessary.
2. In `S78/Compact.lean:22-63`, `Azero` is written directly as a rank-one term plus a Bochner integral of rank-one operators in $\mathcal{B}(X)$:
   $$A_0 x = \frac{N_A(1)}{N_B(1)} x(1)\cdot \mathbf{1} + \int_0^1 s^{\delta - 3/2}\bigl(x(1-s) - x(1)\bigr)\,(0, \operatorname{lam}\ell\,s)\,ds.$$
   - By `S78/Eval.lean:89-105` (`norm_ev_one_sub`), $\|\operatorname{ev}(1-s) - \operatorname{ev}(1)\| \le (1-2\delta)^{-1/2} s^{1/2}$.
   - By `S78/Trans.lean:119-125` (`norm_lam_le`), $\|(0, \operatorname{lam}\ell\,s)\|_X \le \|\ell\|_{L^2(\mathbb{R})}$, uniformly in $s > 0$ (since $t^{-1/2}\operatorname{Re}\ell(\log t - \log s)$ has $L^2(0,1)$ norm bounded by $\|\ell\|_{L^2(\mathbb{R})}$ under $u = \log(t/s)$).
   - Thus the integrand `rankOne h l s` is continuous on $(0,1)$ with operator norm $O(s^{\delta - 1}) \in L^1(0,1)$ (`S78/Compact.lean:26-50`, using $\delta > 0$).
   - Since `volume.restrict (Ioo 0 1)` is a probability measure and `(finRank X X).topologicalClosure` is closed and convex, the Bochner integral lies in `(finRank X X).topologicalClosure` (`S78/Compact.lean:56-63`).
   - Thus $A_0$ is in fact nuclear (trace-class), hence a norm limit of finite-rank operators (`Approx A₀`).
3. The scaling in `T_B A_0 = T_A J` is genuine and non-degenerate:
   - `toFun_lam` (`S78/Trans.lean:215-261`) and `toFun_ell` (`S78/Ell.lean:265-278`) show that $t \mapsto \operatorname{toFun}\delta\,(0, \operatorname{lam}\ell\,s)(t)$ equals $s^{1/2-\delta}\operatorname{Re}\int_{\mathbb{R}} K(P(\xi)) e^{(P(\xi)-1)\log(t/s)}\,d\xi$.
   - `TB_lam` (`S78/Ell.lean:337-361`) applies Fubini and Mellin inversion (`mellinInv_mellin_eq` on `aM t = ap(1/t - 1)`, which is continuous everywhere because $a(0) = 0$, `S78/Ell.lean:36-48, 224-256`) to get $T_B(0, \operatorname{lam}\ell\,s)(v) = s^{1/2-\delta} a(v/s - 1)\mathbf{1}_{v > s}$.
   - Multiplying by $s^{\delta - 3/2}$ yields $s^{-1} a(v/s - 1)\mathbf{1}_{v > s}$, and substituting $s = v/(1+r)$ in `T_Azero` (`S78/Compact.lean:74-166`) recovers $T_A(J p)(v)$ on all of $[0,1]$ (with $v = 0$ handled separately at `S78/Compact.lean:96-107`).

---

## 2. Definitions & Non-Degeneracy Check

Checked against `aim397-boundary/AIM397/Definitions.lean`, `aim397-proofs/nonreal-zero/NonrealZero/Defs.lean`, `aim397-proofs/assembly/AIM397/Interface.lean`, `aim397-proofs/assembly/AIM397/Assembly.lean`, and the paper:

- **Kernels and symbols** (`NonrealZero/Defs.lean:31-48`, `Interface.lean:32-74`): `alpha = 9/5`, `beta = 4/5`, `G = 2 cos(π/5)`, `c = sin(π/5)/π`, `d(r) = r^(2α) - G r^α + 1 > 0` (`Ell.lean:21-33`), `a(r) = r^α/d(r)`, `b(r) = r^(α-2)/d(r)`, `N_A`, `N_B`, `TA`, `TB`, `J`, `Lfun` all match the paper (§1.2–1.3, §5.2) verbatim. For $x \in X$ and $v \in [0,1]$, `toFun δ x` is continuous on $[0,1]$ (`Assembly.lean:87-89`) and $a, b \in L^1(0,\infty)$, so `TA` and `TB` are genuinely Bochner integrable (no junk `0` from divergent integrals).
- **Spaces `X`, `Y` and operators `RepTB`, `RepL`** (`Interface.lean:97-127`):
  - `X = ℝ × Lp ℝ 2 (volume.restrict (Ioo 0 1))` is the standard nontrivial infinite-dimensional Banach space with norm equivalent to $|p(0)| + \|t^\delta p'\|_{L^2}$. `Assembly.mem_X_iff` (`Assembly.lean:146-181`) proves unconditionally that `toFun δ` identifies `X` with $\{p \in AC[0,1] : t^\delta p' \in L^2(0,1)\}$.
  - `Y T = X ⧸ T.ker` with quotient norm matches §4.3 (`aim397-existence-proof-20261227.md:237-240`), and `Yfun` is injective (`Assembly.lean:193-199`).
  - `Admissible δ` (`Interface.lean:108-109`) matches §3 (`0 < δ < 1/2` and $N_B \neq 0$ on $\operatorname{Re} P = 3/2 - \delta$).

---

## 3. Consistency of `Prop` Hypotheses (`Sec1Kernels`, `Sec3`, `Sec4`)

All three open `Prop` hypotheses in `Interface.lean` are mathematically true, mutually consistent, and faithful to the paper (none is vacuous or over-strengthened):

- **`Sec1Kernels`** (`Interface.lean:177-190`):
  - $a, b \in L^1(0,\infty)$ (as $r \to 0^+$, $a \sim r^{9/5}, b \sim r^{-1/5}$; as $r \to \infty$, $a \sim r^{-9/5}, b \sim r^{-19/5}$) and $c\int a = c\int b = 1/\alpha$ (Lemma 1.2).
  - Equation (1.2) for `eKer`, `wKer` (unused by `s7-s8`).
  - Integrability of $a(r)(1+r)^{-s}$ and $b(r)(1+r)^{-s}$ for $\operatorname{Re} s \ge 0$, analyticity of $N_A, N_B$ on $\operatorname{Re} s > 0$, and $0 < N_A(s) < N_B(s)$ on $(0,\infty)$ (Lemma 1.3).
- **`Sec3`** (`Interface.lean:194-202`):
  - `s7-s8` uses only the fourth clause (`h3.2.2.2` at `Ell.lean:133`), specifically $\|N_A(P)/N_B(P)\| \le C\|P\|^{-2}$ on $\operatorname{Re} P = 3/2 - \delta$ for admissible $\delta$ (Corollary 3.2). The other clauses (Lemma 3.1, finiteness of zeros in $\operatorname{Re} P \ge 1$, existence of admissible $\delta$) are standard and consistent with the paper.
- **`Sec4`** (`Interface.lean:206-214`):
  - `sec7` uses only `FiniteDimensional ℝ T.ker` (`Main.lean:29`, Lemma 4.3).
  - `sec8` uses only the power-inclusion clause (`hpow`, applied solely at integer $P = j+1 \ge 2$ where $(0:\mathbb{C})^j = 0$, `Dense.lean:119-127`) and polynomial density (`hdense`, `Dense.lean:189`, Lemma 4.2).
- **`Sec6` is not assumed** by `s7-s8`; `exists_Azero` proves the first half of `Sec6` (Lemma 6.1) outright from `Sec1Kernels` and `Sec3`.

---

## 4. Faithfulness of Proved Statements to the Paper and `Assembly`

- **`sec7 : Sec1Kernels → Sec3 → Sec4 → Sec7`** (`S78/Main.lean:25-39`, `Interface.lean:245-248`):
  - Proves `L.IsFredholm` (Mathlib's Banach-space Fredholm structure, which provides `isClosed_range` for `Assembly.prop_8_2` at `Assembly.lean:223` and `closedComplemented_ker` for `Assembly.theorem_M_of_sections` at `Assembly.lean:273`) and `(finrank ℝ L.ker : ℤ) - finrank ℝ (Y T ⧸ L.range) = finrank ℝ T.ker`.
  - Matches Corollary 7.2 (`aim397-existence-proof-20261227.md:395-398`).
  - The abstract Fredholm/index engine `fredholm_comp` (`S78/Fred.lean:65-151`) is proved cleanly from Neumann-series invertibility of `1 + (A - F)` for $\|A - F\| < 1$, algebraic index 0 of `1 + G` for finite-rank `G` (`index_one_add`, `S78/Fred.lean:14-37`), and `IsFredholm.of_isQuasiInverse`.
- **`sec8 : Sec1Kernels → Sec4 → Sec8`** (`S78/Dense.lean:99-206`, `Interface.lean:251-252`):
  - Proves `DenseRange L` in the quotient topology on `Y T`, following Lemma 8.1 (`aim397-existence-proof-20261227.md:403-411`): `L` is upper-triangular on monomials with nonzero diagonal `1 + (-1)^j N_A(j+1)/N_B(j+1)` (since $0 < N_A(j+1) < N_B(j+1)$), so all polynomial classes lie in `L.range`, and `norm_mk_le` transfers density from `X` to `Y T`.
- **`exists_Azero`** (`S78/Main.lean:17-22`):
  - Proves existence of `A₀ : X →L[ℝ] X` with `Approx A₀` and `EqOn (toFun δ (T (A₀ x))) (TA (J (toFun δ x))) (Icc 0 1)` for every `T` with `RepTB δ T`, strictly strengthening the first half of `Sec6` (`Interface.lean:234-236`).
- **Frozen hashes and recorded audit**:
  - `sha256sum -c FREEZE.sha256` in `research/batch3/work/aim397-boundary/` passed for all 5 frozen files.
  - `S78/Audit.lean` and `CHECK.out` record clean compilation at Lean 4.33.1 / Mathlib `0df444a360ea`, no forbidden words (`sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`), and axioms `[propext, Classical.choice, Quot.sound]` only for `sec8`, `sec7`, `exists_Azero`, `fredholm_comp`, and `TB_lam`.

---

## 5. Minor Non-Blocking Observations

- `CHECK.out:62-104` shows cosmetic linter warnings in `S78/Fred.lean:93`, `S78/Dense.lean:34,44,53,63`, `S78/Trans.lean:130`, and `S78/Compact.lean:90,91,100,122,123` (deprecated dot-notation `add_apply`/`smul_apply`/`sub_apply`, unused `beta_reduce`, `haveI` on a `Prop`). None affects mathematical or formal soundness.

---

## 6. What Was Not Checked

- **No Lean execution or rebuild**: Per review instructions, Lean and `check.sh` were not run; compilation, typechecking, and axiom outputs are taken from the recorded `CHECK.out` and source inspection of `Audit.lean` and `S78/*.lean`.
- **Open hypotheses and upstream/sibling modules**: The proofs of `Sec1Kernels`, `Sec3`, `Sec4`, `Sec5`, `Sec6` (the map `Φ`), `Sec9`, `Foundations`, and `NonrealZero` (beyond `NonrealZero/Defs.lean`) were not inspected or verified.
- **Unrelated folders**: No old AIM397 numerical stage folders or speed-up branches were opened or inspected.
