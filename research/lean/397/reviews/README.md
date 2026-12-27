# Reviews

**Every review here was done by an AI system. No human has reviewed any part of this work.** All were source-only: the reviewers ran no Lean. The files are copies, unchanged except that a home folder name in 16, a machine name in 17 and 18 and the local links in 20 were removed or shortened. Paths and commits in them refer to our private research repository. GPT is OpenAI's, Gemini is Google's; neither wrote the proof. Claude is Anthropic's and did write it, so review 17 is not independent.

| File | Subject | Reviewer | Verdict | Afterwards |
|---|---|---|---|---|
| 01 | Specification, draft 1 | GPT | PASS | draft 2 changed the text; see 03 |
| 02 | Specification, draft 1 | Gemini | PASS WITH FIXES | fixes made in draft 2 |
| 03 | Those fixes | Gemini | PASS | – |
| 04 | Frozen definitions and 19 statements | Gemini | PASS WITH FIXES | the fix was a typecheck at Lean 4.33.1; done, files unchanged |
| 05 | Same | GPT | PASS | – |
| 06 | Hand proof, **earlier text** | GPT | SOUND WITH FIXES | wording fixes made; the text was later rewritten to follow Lean |
| 07 | Those fixes, **earlier text** | GPT | VERIFIED | does not cover the present `docs/PROOF.md` |
| 08 | `Foundations`, `Isospectral`, `NonrealZero` | GPT | PASS WITH FIXES | the fix concerned check scripts, not Lean |
| 09 | `Kernels` | Gemini | PASS | – |
| 10 | `Interface`, `Assembly`, `Sanity` | Gemini | PASS WITH FIXES | `Sec6` strengthened; change passed in 13 |
| 11 | `BridgeS4`, `S9` | Gemini | PASS | – |
| 12 | `S78` | Gemini | PASS | – |
| 13 | `S56`, final theorems, statement fidelity | Gemini | PASS WITH FIXES | fixes made in `Final.lean` and the check scripts; **not rechecked by a reviewer** |
| 14 | Candidate sources at 0f86293, statement match | GPT | PASS WITH FIXES | fixes concerned the check script and dependency provenance; did not cover `Solution.lean` or this package |
| 15 | This package at 319cc42: statements, pins, checksums, wording | GPT (Astra) | PASS WITH FIXES | numerical record, wording and this list updated; **those edits not rechecked**. Did not re-review the proof |
| 16 | This package at 319cc42 | Gemini | PASS WITH FIXES | numerical record, licence wording, provenance note and this list updated; **those edits not rechecked**. An upstream AIM CI Comparator run is still outstanding |
| 17 | The separate public folder: definitions, statements, top-level proof chain, evidence | Claude Opus 5.6 (**not independent**) | no serious fault; documentation fixes | fixes made; **not rechecked** |
| 18 | The same public folder | GPT (Astra) | no serious fault; publication fixes | fixes made; **not rechecked** |
| 19 | **Final review:** this whole package at 165d80d, including `docs/PROOF.md`, reuse and attribution | GPT (6.3 Astra) | proof APPROVE; fidelity and documentation REQUESTED CHANGES, text only | text corrected; **not rechecked** |
| 20 | **Final review:** the same, with most depth on reuse and attribution | Gemini (4 Neon) | fidelity APPROVE; proof text and documentation REQUESTED CHANGES, no Lean fault | text corrected; duplicated helper lemmas and old comments left, see below; **not rechecked** |

Reviews 19 and 20 found no fault in the Lean proof and no sign of uncredited code. Both noted helper lemmas proved more than once inside the package; review 20 also listed out-of-date comments and paths in the Lean files. We left these alone, because changing any Lean file would mean checking everything again. Neither reviewer read every proof file line by line; each lists what it sampled or skipped.

GPT reviews are one model family however many there are. Rows 01–20 describe the state when written.

## What is missing

1. A line-by-line second reading of every proof file. Reviews 19 and 20 sampled or skipped some.
2. A recheck of the text corrections made after reviews 19 and 20.
3. Review of `NUMERICAL_TARGETS.md` **before** the proofs, as the AIM protocol asks. This can no longer be done.
4. A run of AIM's own unmodified CI.
5. Any human review.
