# Phase 1 — mini-librarian script + log

Status: **prepared, not launched** (2026-12-22). Pending the operator's
choice: launch it, or have an external reviewer attack it first. An external
graph project is neither installed nor run; this is original code with the
salvaged edge format.

## Exact scope of the first run
- Read-only inputs: work notebooks and the record. Nothing is written there.
- Only outputs, in `relative/example/path`: an explicit-bridge index, an
  append-only pull log, and proposals. No writes to the private core,
  personality, Hot, or the live record.
- Explicit bridges only in this phase. Inference is a separate phase A and
  does not enter until its own yes: no INFERRED is presented as fact.
- No network, no hooks, no install, no external bridge, no semantic pass. An
  external bridge is left for a later phase, with closed rules and
  content-free signals only.

## Format of each bridge
Origin, destination, type, confidence (`EXTRACTED` / `AMBIGUOUS` in this
phase), exact source file:line, scene date, `also_seen` with all repeated
evidence, and a `no_scene` mark when scene or date is missing. Nothing is
silently merged: if two pieces of evidence collide, both arrive.

## How a pull answers
- Only when the central ego explicitly asks. Zero proactive queries.
- It returns flat evidence, with no ranking or conclusions: bridges with
  source, ambiguous items marked with their candidates, contradictions shown
  clashing with dates, and `no_scene` items unpromoted.
- The gate attaches Hot, echo, and cost notices next to the evidence; it does
  not deny reads. It brakes only actions, sends, and writes.
- It fails open: if the index is stale or incomplete, it says so instead of
  delivering a mutilated map as complete.

## Log of each pull
Date, question or reason, bridges returned by confidence, how many `no_scene`
and ambiguous, whether it contributed a bridge the simple memory did not have,
hit or miss, and approximate cost. An accumulated `no_scene` register, to see
the pattern, not just the case.

## Acceptance tests before touching the live corpus
1. Repeat the toy corpus: it must hold 20/20, silent merges 0, and `no_scene`
   marked, or it does not pass.
2. Ambiguity: a name with two destinations returns both candidates marked,
   never chooses on its own.
3. Contradiction: two opposing sources both arrive, with dates, with no
   hierarchy verdict.
4. Provable read-only: input file hashes identical before and after; the only
   writes are in the mini-librarian folder.
5. Determinism: two runs over the same corpus give the same index.

## Measurement and exit
One week in parallel with the simple memory, without replacing it. Reported to
the operator: percentage of real queries where it contributed a new bridge,
false bridges, accumulated `no_scene`, and gate_misses. Promotion if it
contributes in 30% or more; if under 15%, the ego decides whether to archive.
The threshold archives nothing on its own.

## External-reviewer corrections accepted (2026-12-22)
- The toy 20/20 test is a sanity check, not an acceptance gate.
- Test 6: identical private-core hashes and an openings register; the script
  does not open the private core even to read, with forbidden paths enumerated.
- Test 7: fault injection (broken file, empty, symlink, path with ..) with a
  case-by-case fail-open table: what it does, what it writes, what it reports.
- Test 8: precision with 20 trap patterns; none comes out EXTRACTED, at most
  AMBIGUOUS with candidates.
- Explicit bridge defined with positive and negative examples before coding;
  AMBIGUOUS candidates mechanical only, all that meet the criterion, with no
  ranking and no "most likely".
- Log with a fixed schema, append-only and verifiable by hash chain; each
  entry with a source citation file:line, date, type, confidence, candidates,
  and `no_scene`.
- Pre-registered measurement sheet for the parallel week: what is noted per
  query and what it is compared against, before starting.
- Outputs verified by real path before writing; if a symlink resolves outside
  the allowed folder, it aborts. The agent's nuance: the folder lives in the
  workspace so it persists; the lock is not leaving that folder, not leaving
  the workspace.
- Nothing from an external graph project is imported or run; a query-log lock
  stays off in case someone introduces one.

## Test 9 — age-based compaction (2026-12-22)
The operator's hypothesis still needed checking: the system might dismiss or
compact by age/date even when the context is not full. Three separate
surfaces, not to be mixed: injected every turn, read on demand, conversation
compacted by age. A live protocol runs elsewhere, verdict 2026-12-29; this
phase does not contaminate it.
- The script does not order, demote, or expire bridges by age: an old bridge
  with a scene is worth the same as a new one; the date is scene metadata,
  never weight.
- Each bridge and log entry stores its source's creation and modification and
  its hash, to measure later whether the old falls off more.
- In the toy: identical content in an old file and a new file must give the
  same index and the same pull; if it differs, that is a script failure.
- In the parallel week: note hits and misses by source age, to feed the
  verdict on the 29th without touching dates.
- Nothing is copied to renew a date before the verdict; renewing first ruins
  the test. If the verdict confirms age, renewal is tested first on a copy
  with an identical hash, and the operator approves any live replacement.
