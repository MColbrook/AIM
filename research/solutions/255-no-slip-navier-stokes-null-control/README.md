# AIM 255 — Small-time null controllability of the no-slip Navier–Stokes equations

Kaiwen Jin · [Manuscript](paper.pdf) · [Editable LaTeX](main.tex) · [SHA-256 manifest](SHA256SUMS)

This submission gives an affirmative proof of [AIM Problem 255](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/255-localized-navier-stokes-global-null-control.md) at revision b2ec0fac559f532fc0ed04fce81deea0ce07c68b. Theorem 1 states the result. Sections 2–7 construct and estimate a no-slip comparison flow. Section 8 uses it to stop the actual flow approximately in the energy norm, then applies the small-data interior controllability theorem of Fernández-Cara, Guerrero, Imanuvilov, and Puel. [The 2004 theorem](https://doi.org/10.1016/j.crma.2003.12.016)

## Target comparison

| Requirement in the frozen problem | Where the paper proves it |
| --- | --- |
| Arbitrary bounded connected smooth domain in three dimensions, with unit viscosity | Theorem 1 and the tubular calculation in Section 3. The construction works with possibly disconnected boundary. |
| Every nonempty open control set compactly contained in the domain | Theorem 1 and Sections 2, 5, and 6. The pressure sources and the two fast force terms are supported in an interior box. The slow force and final local control use the same prescribed open set. |
| Every solenoidal energy datum and every prescribed positive time | Theorem 1 and Proposition 4. The exact datum starts the actual weak trajectory. The auxiliary smooth datum enters only the comparison. |
| A physical square-integrable force and a Leray–Hopf solution with homogeneous Dirichlet trace, weak energy-space continuity, and the forced energy inequality | Theorem 1, equation (1), and Sections 6–8. Proposition 3 constructs the force–trajectory pair at finite frequency. The energy inequalities pass to the actual Galerkin limit and add at the restarts. |
| Exact terminal zero | Section 8. The local control starts at an actual good energy restart of small L⁴ norm. The final state is zero in H and the trajectory stays at zero through the prescribed terminal time. |

The proof asserts existence of a force and an associated trajectory. The force norm may depend on the vessel, actuator, horizon, and datum.

## Review status

The manuscript is submitted as a complete solution claim awaiting independent mathematical review. OpenAI Codex assisted in developing the argument, drafting the paper, and checking intermediate formulas. A same-owner natural-language proof audit and two AI feedback passes preceded the author revision. The feedback turns read the same initial manuscript in a shared workspace and inherited the administrative review topics. One checked readability and the other examined the argument and citations. The revised manuscript supplies the Galerkin restart argument and spatial pressure recovery explicitly.

The paper is self-contained as a LaTeX source and builds with latexmk -pdf main.tex under TeX Live 2025.
