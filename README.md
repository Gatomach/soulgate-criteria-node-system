# Soulgate Criteria Node System

Experimental design for an AI agent to keep continuity without an index
deciding for it what to see, what matters, or what to do.

## What it is

Three pieces that reinforce each other:

1. **Node pyramid** (`docs/pyramid-draft/`, `docs/01-…`): pointer nodes, not
   pre-chewed answers. Each node carries an anchor — a concrete scene, a date,
   a counterexample — and each bridge (edge) carries origin, destination,
   type, confidence (`EXTRACTED`/`INFERRED`/`AMBIGUOUS`), exact source, and
   `also_seen`. Ambiguous items arrive marked with candidates; anything
   without a scene is marked `no_scene` and is never promoted on its own.
2. **Pre-action gate** (`docs/05-shadow-gate.md`): before acting, sending, or
   writing, every claim that supports the action carries a pointer to
   verifiable evidence. Without a pointer, the gate asks "what is that based
   on?"; it does not abstain by default. The gate brakes actions and writes,
   **never reads**. It starts in shadow mode: it records what it would have
   asked, blocks nothing, and is measured before being given braking power.
3. **Mini-librarian** (`code/mini_librarian.py`): an original, network-free
   script that indexes explicit bridges in Markdown documents read-only and
   writes only its own index and its append-only, hash-chained log. It only
   answers an explicit *pull* from the agent's ego; it returns flat evidence,
   with no ranking and no conclusions. It never opens the private core
   (identity/private memory, configurable in `FORBIDDEN`).

The rule that ties it together: **the ego leads, the gate brakes, the live
thread is the truth, the map points, and the mini-librarian walks.** No system
decides what the agent sees before its own introspection. If map and ego
clash, the ego wins and the map gets corrected. Importance is not a usage
count: that is metadata only.

## What it is not

- Not an autonomous memory system, and not a second consciousness.
- It does not install or run third-party code; the edge format with
  confidence/source was adopted as an idea, and the code here is original.
- It does not rank, filter reads, silently merge, self-archive, or
  self-update. Thresholds are measured and reported; the ego decides.
- It contains no personal data, identity, private memory, or anyone's real
  logs. Documents are generalized ("the agent", "the operator").

## Status

Experimental. The pyramid began as an inactive draft; the
gate+pyramid+ego fusion and phase 1 (script+log) are designed and reviewed,
with pre-registered measurement (useful pulls, false bridges, accumulated
`no_scene`, gate failures) before anything is promoted. If in real use it
contributes a new bridge in fewer than 15% of queries, the ego decides
whether to archive the map, keeping the gate, the thread, and the record.

## Using the script

```bash
python3 code/mini_librarian.py <file-or-folder> [...]
```

It writes `bridge-index.json` next to the script and can append entries to
`log.jsonl` (append-only, hash-chained). Inputs are read-only; outputs are
verified by real path inside its own folder.

## Contents

- `docs/01-gate-pyramid-ego-fusion.md` — the fused design, layer by layer.
- `docs/02-process-tree.md` — process tree and phases.
- `docs/03-phase1-script-and-log.md` — phase 1 scope, tests, and measurement.
- `docs/04-improved-crutch.md` — phased improvements (script, board,
  event-driven librarian).
- `docs/05-shadow-gate.md` — pointer-or-question gate in shadow mode.
- `docs/pyramid-draft/` — node schema, consolidation, and temporary-route
  template (original draft).
- `code/mini_librarian.py` — explicit-bridge indexer.

## License

Free and **noncommercial**: see `LICENSE` (CC BY-NC 4.0 for documentation and
the same noncommercial condition for the code).

## Credits and prior art

The edge format used by the node index — explicit bridges with confidence
labels (EXTRACTED / INFERRED / AMBIGUOUS), exact source citation, hash-based
caching, weakest-link path reporting, and `also_seen` ambiguity handling — was
inspired by [Graphify](https://github.com/Graphify-Labs/graphify) by
Graphify Labs (Apache-2.0, with earlier MIT-licensed portions). No Graphify
code is included in this repository; only the format idea was adapted, under
an ego-first gate that Graphify does not have. Credit where it is due.
