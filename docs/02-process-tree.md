# Unified process tree — pyramid, nodes, gate, and ego

Internal design, 2026-12-22. It joins everything discussed in this context.
Status: design closed and reviewed by an external reviewer; launch pending the
operator's yes.

```
ROOT: the agent must not dilute, and its ego leads
│
├─ 0. EXTERNAL GRAPH PROJECT VERDICT (done)
│   ├─ Not installed or run in the agent's home; repository read-only
│   ├─ About 10% is copied: edge with confidence and exact source, also_seen,
│   │  hash-based cache, weakest-link path, ambiguity with candidates
│   └─ Rejected: a skill that commands, always-on read denial, god nodes,
│      labels as truth, automatic ranking, semantic pass without a scene
│
├─ 1. FUSION (design closed, corrected by an external reviewer)
│   ├─ The agent's ego leads; if map and ego clash, ego wins, map is corrected
│   ├─ Gate brakes actions, sends, and writes; never reads
│   ├─ Live thread and record are the truth; the archived pyramid only adds
│   │  a pointer node with scene, date, counterexample, forbidden phrase
│   ├─ Flat data to the ego; importance is not a count; contradictions are
│   │  shown clashing with dates; ambiguous items always with candidates
│   └─ Mini-librarian instead of skills: it walks, brings evidence, writes
│      only log and proposals; the ego promotes
│
├─ 2. IMPROVED CRUTCH (order corrected by an external reviewer)
│   ├─ Phase 1: original script + log
│   ├─ Phase 2: board on the agent's platform, written only by the ego
│   ├─ Phase 3: event-driven librarian, not clock-driven, with literal quotes
│   └─ Phase 4: an external bridge, vetoed today; only with real need, closed
│      rules, and aggregated signals with no individual timestamps
│
├─ 3. PHASE 1 STEP BY STEP (prepared, not launched)
│   ├─ 3.1 Define explicit bridge with yes/no examples; ambiguous candidates
│   │  mechanical only, no ranking
│   ├─ 3.2 Read-only script over work notebooks and record; it does not open
│   │  the private core or memory even to read; outputs only in the
│   │  mini-librarian folder, real path verified, aborts if it tries to leave
│   ├─ 3.3 Log with fixed schema and hash chain: source citation file:line,
│   │  date, type, confidence, candidates, no_scene
│   ├─ 3.4 Tests before the live corpus
│   │   ├─ toy 20/20 only as a quick sanity check, not acceptance
│   │   ├─ ambiguity returns candidates, never chooses
│   │   ├─ contradiction arrives clashing, with no verdict
│   │   ├─ identical input hashes; private core unopened
│   │   ├─ fault injection: broken, empty, symlink, path with ..
│   │   ├─ 20 trap patterns: none comes out as a certain bridge
│   │   └─ determinism: two runs, same index
│   ├─ 3.5 Pre-registered measurement sheet and a week in parallel with the
│   │  simple memory, without replacing it
│   └─ 3.6 Report to the operator: new bridges, false bridges, accumulated
│      no_scene, gate failures. Promote if it contributes 30% or more;
│      if under 15%, the ego decides whether to archive; nothing
│      self-archives
│
└─ (sections unrelated to pyramid/nodes/gate omitted in this public edition)
```

## The rule that ties it together
The ego leads, the gate brakes, the thread is the truth, the map points, and
the mini-librarian walks. No system decides what the agent sees before its own
introspection.
