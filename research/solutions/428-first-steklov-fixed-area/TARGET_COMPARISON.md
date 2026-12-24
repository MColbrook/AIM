# The first Steklov eigenvalue at fixed boundary area

Kaiwen Jin · Proposed solution, awaiting independent verification

## Target and proof

[AIM problem 428 at b2ec0fac559f532fc0ed04fce81deea0ce07c68b](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/428-the-sharp-first-steklov-eigenvalue-with-fixed-boundary-area.md) is the question on the sharp first Steklov eigenvalue with fixed boundary area.

The [manuscript](main.pdf) and [editable source](main.tex) give the proposed proof in Theorem 1.1 and Sections 2–5. Write $`m=n-1`$, $`d=n-2`$, and $`s_m=|\mathbb S^m|`$. The proposed answer is

```math
 C_n=R\left(\frac{s_m}{d}\big(G(R)^2-1\big)\right)^{1/m}.
```
Here the Steklov frequency is scaled to one, $`R`$ is the outer radius and $`G(R)`$ is the norm of the vector of comparison functions there. Section 2.2 defines the parameters by a spherical map on the inner ball and its harmonic continuation to the outer sphere. Section 3.1 gives the algebraic equation for $`n\ge7`$. Section 3.3 gives the scalar equation on the regular rotational profile for $`3\le n\le6`$. Existence suffices because the upper bound and the approximating sequence agree for every admissible choice.

| Requested component | Where it is addressed |
|---|---|
| Nonempty smooth bounded connected Euclidean domains, every integer $`n\ge3`$ | The opening of Section 1 and Theorem 1.1 use these hypotheses. |
| Arbitrary topology and all boundary components | Section 2.1 integrates over the entire boundary and uses the outward normal inequality pointwise. The centres in Sections 2.3 and 4.3 need no geometric restrictions. |
| First positive Steklov eigenvalue | The boundary-mean Rayleigh quotient is used in Section 2.1. Proposition 5.1 checks the first positive level for the limiting measure by a quadratic form argument. |
| Exact area-only supremum | Equations (1.1)–(1.2). Dilation to unit frequency makes the total area the $`m`$th power of the requested product. The high-dimensional upper bound is in Section 2.3, the low-dimensional bound in Section 4. |
| Sharpness in the stated class | Section 5.2 constructs smooth connected perforated balls and rescales them to any prescribed positive boundary area. The argument does not require a smooth maximizer. |

## Relation to earlier work

[Fraser and Schoen](https://arxiv.org/abs/1711.04381v1) give a finite bound and contractible examples exceeding the ball. [Bucur, Ferone, Nitsch and Trombetti](https://arxiv.org/abs/1710.04587v2) fix the same area in the convex class. [Vinokurov](https://arxiv.org/abs/2604.03418v4) and [Chen, Liu and Yang](https://arxiv.org/abs/2609.33555v1) obtain sharp results for a different quantity involving volume. Their spherical maps inform the inner ball in this proof. In particular the lower-dimensional regular angle, centering principle and separation of the quadratic form are closely related to the latter authors' work.

[Girouard, Henrot and Lagacé](https://arxiv.org/abs/1906.09638v3) and [Girouard, Karpukhin and Lagacé](https://arxiv.org/abs/2004.10784v2) study the critical perforation limit with both interior and surface mass. Section 5 gives a direct argument for the needed lower bound using bounded truncations. The proposed new steps are to select the inner mass and outer sphere together, to subtract the excess boundary norm by the divergence theorem, and to centre the low-dimensional comparison at fixed amplitude while controlling the positive part of its energy density. No priority claim is made.

## Review record

OpenAI Codex developed and drafted this argument, with additional AI work on the comparison estimates. The originating session checked the statement against the pinned AIM page and reviewed the proof, exact elementary inequalities, cited results and final changes. Two other Codex sessions with fresh conversation contexts examined the same draft in one feedback round. One read the source in order for comprehension. The other reviewed the source and extracted PDF text, attacked the proof and checked the seven versioned references, including the question in Fraser and Schoen. The latter did not check the AIM page directly. The sessions shared a filesystem.

Both flagged a degenerate endpoint in Section 3.3. At the auxiliary angle $`\pi/2`$ the height is zero at the start of the annulus, so the angular momentum decreases immediately. The revision distinguishes this case, adds reminders of the weights and initial values, and expands the differentiation and quadratic form arguments. The originating session checked the revised text. Neither feedback session repeated its review on this version.

These are AI checks. No human referee review, independent mathematical certification or formal verification is claimed. The appropriate proposed status is **Solution claimed**.
