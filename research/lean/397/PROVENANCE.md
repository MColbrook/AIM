# Provenance

27 December 2026. **AI-written, AI review only. No human mathematician has checked the proof, the statement or the definitions.** Novelty is not established.

## Sources

- 70 Lean files are byte-for-byte copies from our private research repository at commit `0f86293`, folder `research/batch3/work/`. Only locations changed: `aim397-boundary/AIM397/Challenge.lean` is now `Challenge.lean`, and `final/Final.lean` is now `AIM397/Final.lean`.
- `Solution.lean` is new. It repeats the 19 frozen statements and points each to the theorem already proved. It adds no mathematics.
- `docs/SPEC.md` is an unchanged copy of the specification.
- `docs/PROOF.md` is **no longer an unchanged copy**. On 27 December 2026 it was rewritten to follow the Lean proof; no Lean file was changed. Reviews `19` and `20` cover the revised text; the corrections they asked for were then made and have not been rechecked. Reviews `06` and `07` apply to the earlier text, SHA-256 `92acde679e42531e21cf4addf1ce4457f6ec29e1bdd2aef9582e33d653a827a7`. `docs/SPEC.md`, reviews `02` and `07`, and `verification/linux-2026-12-27/result.json` also record that earlier hash. They were left as they are, because they say what was read or present at the time. The Comparator does not check this text file.
- `verification/joint-*` come from the same commit. In `joint-check.sh.txt` the home folder was replaced by `$HOME`.
- `reviews/01` to `20` are copies, unchanged except as noted here. A home folder name was removed from `16` and a machine name from `17` and `18`. They do not all come from `0f86293`: `13` was committed after the commit it reviewed, and its fixes are part of `0f86293`; `14` to `18` were written after `0f86293`. `19` and `20` are the final reviews of the whole package at private commit `165d80d`; in `20`, links to local files were shortened to relative paths.

Comments in the copied files were written while work was in progress. Some still say "open", "conditional" or "nothing here is proved", or name files by their old location. They were left alone so that the files stay identical to those reviewed.

## Who did what

| Step | By |
|---|---|
| Specification, written proof (both versions), definitions, statements, Lean proofs, this package | Anthropic Claude Opus 5.6, with Claude Sonnet 5.6 credited as co-author on many of the commits (AI) |
| Reviews | OpenAI GPT and Google Gemini (AI), and one non-independent review by Claude Opus 5.6; see [reviews/](reviews/README.md) |
| Research coordination and human submission | Theo Coates (Theo7c) |

## Timing to disclose

Upstream asks for `NUMERICAL_TARGETS.md` before the proofs. Ours was written afterwards, for this package. The specification it restates was written, reviewed and frozen before the proofs. No later review can change that timing. The file was reviewed afterwards (reviews `15`, `19`, `20`).
