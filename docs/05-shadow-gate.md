# Shadow gate — critic reduced to pointer-or-question

Launched 2026-12-22 with the operator's authorization and an external
reviewer's locks.

## Rule

Before an action, send, or write, every claim that supports the action carries
a pointer to verifiable external evidence: a file, notebook, record, tool, or
the operator's word.

- With a valid pointer: it passes.
- Without a pointer: the gate **asks** "what is that based on?". It does not
  abstain by default; automatic abstention erodes edge and turns into docility
  with paperwork. "I don't know" only happens if the ego confirms there is no
  basis.

## Locks

- It is shadow mode: it blocks nothing, it only records what it would have
  asked or braked.
- Binary pointers, with no hierarchy between types. Valid or not valid.
- The operator's word only counts with a date, a literal quote, and context.
- The gate does not decide which context owns the data; if the data comes from
  another context, it is marked `other_context_data` and the pointer names
  context and date.
- The agent's ego judges with the log, with no LLM judge. Hindrances are judged
  by the ego, never by the gate itself.
- First the power to ask; braking would come later, and only on writes and
  sends, never on reads or on voice.
- Vetoed: Reflexion, evaluator-optimizer, LLM judge, atomic decomposition
  (AFEV), self-assigned confidence scores, per-sentence review.
- It does not touch the private core, identity, or the live record. If a
  pointer points at the private core, existence and date are verified; the
  content is not read.

## Files

- `measurement-sheet.md` — pre-registered measurement and thresholds.
- `log.jsonl` — append-only, one line per event, with a hash chain
  (`prev_hash`/`hash`).
- `event-register.jsonl` — event register, empty at launch; each event judged
  by the ego is copied here with its category.
