# AIM397 release: fault hunt (Claude Opus 5.6, 27 December 2026)

> AI review, by the same model family that wrote the proof, so not independent of it. No human review. Release state: commit `42add82` (candidate and patch from `42f10f0`).

## Verdict

**No serious fault found.** I found nothing wrong with the Lean definitions, the theorem statements or the match to the problem asked. One publishing defect must be fixed in the release folder (F1). The rest are smaller documentation and evidence faults.

I did not re-prove anything or run real Lean. "Proved" below relies on the saved logs and on reading the top-level proof chain.

## Confirmed faults

Paths starting `RC/` are in `research/AIM397-release-candidate/`. `PATCH` is `research/releases-prelim-aim397/0001-Add-preliminary-solution-claim-Caputo-one-spectrum-p.patch`.

| # | Severity | Where | Fault and evidence | Fix |
|---|---|---|---|---|
| F1 | **Medium: fix before publishing this folder** | `RC/VERIFICATION.md:6` | The result cell is the unfilled placeholder `@@REPLAY@@`. The patch has the real text (`PATCH:668`: "22:53:28 to 23:01:03: all 19 matched…"). The patch README also has a PRELIMINARY banner that the folder lacks. These are the only two differences between folder and patch | Copy the patch versions into the folder, or state that only the patch is published |
| F2 | Low to medium | `PATCH:668` | The replay of this folder's `build.sh` has no saved log. The times 22:53:28 and 23:01:03 occur in no tracked file under `research/` except the patch; the commit title only says "replay passed". The claim may well be true, but it cannot be checked from the repository | Save the replay log and ship it |
| F3 | Low to medium | `RC/records/CHECK-[machine name].out`; `RC/VERIFICATION.md:3-7` | The one shipped log is not from any run in the table, and nothing says so. It is byte-identical to `releases/aim397-lean/verification/joint-CHECK.out`, the earlier run at `0f86293` with an older script. It starts "frozen files unchanged" and has no "pinned …" lines, which `build.sh:17,27` would print. A reader will take it for the `build.sh` output. No Comparator log is shipped either | Label it, or replace it with the replay log; add the Comparator log |
| F4 | Low | `RC/RELATED-WORK.md:5` | "the uniqueness they suggest" is too weak. The AIM page says the 2012 source "explicitly conjectures" single-spectrum uniqueness for every order in (1,2), and our own `batch3/work/aim397-prior-art-20261227.md:9,19` says the same. The reader is not told that the claim would disprove a published conjecture | Say "conjecture" |
| F5 | Low | `RC/aim397-proofs/assembly/AIM397/Interface.lean:8-10`, `assembly/AIM397/Assembly.lean:9-10`, `nonreal-zero/NonrealZero/Defs.lean:22-23`, `kernels/Kernels/Defs.lean:7`, `bridge-s4/BridgeS4/Finite.lean:9`, `nonreal-zero/NonrealZero/Contour.lean:384`, `aim397-boundary/AIM397/Definitions.lean:7` | Comments throughout cite a hand proof ("the paper"), a `SPEC.md` and per-folder `README.md` files that are not in the release, some by private repository path. Some headers also say "OPEN statements only; nothing here is a proof" and "CONDITIONAL". `VERIFICATION.md:11` explains only "private", "draft" and "NOT CERTIFIED". So the README roadmap is the only readable proof | Say this in VERIFICATION.md, or ship the hand proof and the specification |
| F6 | Low | `RC/NOTICE.md:4`, `RC/README.md`, `RC/RELATED-WORK.md:4` | The problem is identified by number, repository and commit, but not by page path. Our prior-art note records that AIM reused number 397 for other problems on older branches | Link `problems/397-can-one-dirichlet-spectrum-determine-a-caputo-potential.md` at the pinned commit |
| F7 | Low | `RC/SHA256SUMS`, `RC/README.md:41` | The list covers 74 files: 72 Lean files, `deps.pins` and the log. It omits `build.sh`, the four Markdown files and `LICENSE`. "Fixes the sources" is true, but the script that does the checking is not fixed by it. In the patch, the root `SHA256SUMS` does cover them | Add them, or say what is left out |

## Suspicions, not confirmed

- **S1. Licence wording (low).** `RC/NOTICE.md:2` puts the folder's text under Apache-2.0. The public repository's `LICENSE.md` (same hash as `releases/aim397-lean/LICENSE.md`) puts notes and documentation under CC BY 4.0, and its "unless a file says otherwise" clause is attached only to software. The folder notice is probably enough, but the two should agree.
- **S2. Private details (low).** `RC/VERIFICATION.md:5` names a private repository commit and Azure, and the log file name includes the machine name "[machine name]". None is a secret. The owner may prefer to drop them.
- **S3. Untested public base.** The public repository is not here, so I could not check that the patch applies to its current head or that its root README and MANIFEST are otherwise right. The new problem folder applies cleanly to an empty repository, with one trailing-whitespace warning.

## What I checked and found sound

**The statement against the question** (AIM page at `29860350`, read through a fetch tool that paraphrased parts of it, plus our stored word check)
- Order: 1 < α < 2 strictly, quantified inside the target, so one order refutes it. The README says this and claims no other order.
- Potentials: real, a.e. measurable, essentially bounded on (0,1). Equality is a.e. on (0,1). `target_iff_strict` and `target_iff_Linfty` rule out a trick from choosing representatives.
- Equation: same Volterra equation, sign (q − λ) and normalisation as the page. The page itself defines the problem by this equation, so no Caputo derivative needs defining.
- Spectrum: order of vanishing at every complex λ, so nonreal zeros and multiplicities count.

**Junk values and vacuity**
- Non-integrable integral = 0: excluded by `integrand_integrable` for every potential and every continuous u.
- 1/Γ(α): `gamma_pos`. Negative base in the power: the integral runs over 0 < t < x only.
- Order 0 at a non-analytic point: `theorem_B` (entire). Identically zero function: `theorem_C`, `theorem_C_orders`.
- Existence and uniqueness of u and Δ: theorems A and A′, not hypotheses.
- Trivial counterexample: `theorem_M'` proves p is not a.e. zero. `sanity_shift` and `sanity_constants` show the definitions do see the potential.
- `theorem_M`, `theorem_N` and `theorem_N_not_target` have no hypotheses. `Final.lean:19-23` supplies every `Sec…` proposition with a proved theorem.

**Proof files:** no `sorry` outside `Challenge.lean`; no `axiom` declaration, `native_decide`, `unsafe`, `implemented_by`, `csimp` or `extern` found by text search. `Final.lean` does not import `Challenge`. `Match.lean` compares statement types, limits the axioms and requires a count of 19.

**README roadmap against Lean:** 0 < N_A < N_B, the zero with real part above 8/5, kernel dimension at least 2, the Fredholm and density step, Phragmén–Lindelöf with Liouville, and the implicit function step all match the interface or the proofs read.

**Verification claims against saved records**
- Comparator: 19 accepted, exit 0, 20:33 elapsed, one-thread wrapper. Every Lean file here except the audit-only `Audit.lean` has its hash in the run's input list (`Match.lean` as a text copy, not compiled there), so "same proof files" holds.
- Azure: times, source commit, nine revisions and "Comparator not run" match `evidence/aim397/azure-run-001/RECORD.md`.
- The stated gaps (late NUMERICAL_TARGETS, no reuse review, no human review) are disclosed.

**Packaging**
- Frozen boundary: `FREEZE.sha256` passes and the release copies are identical. Proof files are identical to `batch3/work/aim397-proofs`.
- `SHA256SUMS` passes in the folder and in the patch. All 81 new files are listed in the patch's root SHA256SUMS and MANIFEST, and their hashes in `SHA256SUMS-release` pass.
- `build.sh`: run with a stub in place of Lean, so this tests the shell logic only. It checked hashes and pins, visited every module, returned 0 on success and 1 when `Match` failed. The pins match the prebuilt packages.
- Licence text is identical to our stored Apache-2.0 copy. No email address, home path, key or token found by text search in the folder. The patch header uses a GitHub no-reply address.
- Attribution: Claude Opus 5.6 and Sonnet 5.6 both appear as co-authors in the commit history of the proof files, as the README credits.

## Not checked

- No real Lean build, Comparator run or targeted Lean check. The section proofs (kernels, s5-s6, s7-s8, s9 and others) were not read line by line; I read the interface, assembly and closing theorems.
- Cited sources: the AIM page and the abstracts of arXiv 1204.2475, arXiv 2612.05406 and the MDPI paper were seen and fit their descriptions. The Springer page failed to load and the Li PDF could not be read, so those two rows are unchecked. Malamud was compared only with our own source note.
- No new novelty search. Other AIM397 package-review reports were not opened.
