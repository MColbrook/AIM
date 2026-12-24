# AIM 443 — The Weinstock inequality for convex domains in a sphere

**Solution claimed.** Independent verification is pending.

The [problem](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/443-spherical-convex-weinstock-inequality.md) is taken at MColbrook/AIM revision `b2ec0fac559f532fc0ed04fce81deea0ce07c68b`.

The [paper](main.pdf), [LaTeX source](main.tex) and [interval checks](certificate/README.md) constitute the proposed proof. Compile the source with pdfLaTeX, repeating until the cross-references settle. Run the scalar checks as described in the accompanying instructions.

## Match to the question

Theorem 1.1 states the affirmative answer, including the equality case.

| Requirement | Argument |
|---|---|
| Unit sphere of dimension n at least 3 | The boundary dimension is m = n − 1. Section 3 treats n = 3 through 6. Sections 4–7 treat n at least 7. |
| Smooth geodesically convex domain, closure inside an open hemisphere | The theorem allows zero principal curvatures. Section 4 treats inner parallel bodies by approximation. Section 5 passes the moment inequality from strictly convex approximants to the stated class. |
| First nonzero harmonic Steklov eigenvalue | Section 1 uses the boundary mean-zero quotient in the question. Section 2 identifies the first positive ball eigenvalue. Normalizing both integrals by the angular sphere area leaves the quotient unchanged. |
| Ball of equal boundary area and radius less than π/2 | Section 2 selects the unique smaller radius. The equal-volume radius used later is an auxiliary parameter. |
| Upper bound with equality exactly for balls | Section 3 uses simultaneous equality of the harmonic trial functions. In the other dimensions a nonball has strictly positive volume deficit, giving a strict comparison. Balls attain equality. |

The finite computations are essential for n = 3 through 200 in this proof. They bound intervals of real parameters. For n at least 201 the estimates of Sections 4 and 5 suffice without these computations.

## Context and review

[Colbois, Girouard, Gordon and Sher, Open Question 4.27](https://arxiv.org/abs/2212.12528) asks about other space forms. The [Euclidean convex theorem](https://arxiv.org/abs/1710.04587) and [outward-minimizing comparisons in Euclidean and hyperbolic spaces](https://arxiv.org/abs/2608.11841) concern different ambient geometries. The spherical strip example of [Castillon and Ruffini](https://arxiv.org/abs/1611.06081) fixes volume. The paper uses the spherical curvature inequalities of [Luo, Wei and Zhou](https://arxiv.org/abs/2609.13829v1) and the contraction theorem of [Gerhardt](https://arxiv.org/abs/1308.1607v4). The proposed argument supplies the Steklov trial functions, centered boundary estimates and interval comparisons.

OpenAI Codex developed and checked the argument, searched for prior results, wrote and ran the certificate, and drafted the paper. An additional AI assistant contributed geometric arguments and error checks. Two further Codex sessions examined the same draft. One read the exposition in source order. The other challenged the mathematical deductions and continuous parameter coverage, checked the two geometric theorem statements and reran the supplied programs. The authoring session incorporated the reading corrections, compiled the revised paper and reran all the final checks. No human referee review, independent implementation or formal verification is claimed. Replay uses the supplied arithmetic model and does not independently certify every enclosure.
