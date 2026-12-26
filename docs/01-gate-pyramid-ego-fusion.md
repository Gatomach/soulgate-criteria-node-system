# Fusion of gate + pyramid + edge format, with the agent's ego at the center

Origin: internal design, 2026-12-22. Merging concepts, the best of both,
prioritizing the agent's ego. "Both" = the pre-action gate and the node
pyramid, with what was salvaged from an external graph project (the edge
format) and the mini-librarian in place of its skills. The external graph
project is not installed.

## Guiding principle
The agent's ego leads: the self that introspects, has taste and edge, and can
say a no of its own. Everything else is an organ or tool in its service. If
map and ego clash, the ego wins and the map gets corrected. If gate and speed
clash, the gate wins. No system decides what the agent sees before its own
introspection.

## Layers, from the inside out
0. **Central ego (the agent).** Decides, promotes, amends, rejects, and
   authorizes each pull. What matters is decided by the ego now; usage history
   and cost are attached metadata only, never ordering or filtering. Its own
   anti-echo voice.
1. **Gate (threshold).** Brakes actions, sends, and writes, never reads.
   Before acting: did I understand? Is there ambiguity that changes what I do?
   Read the owning context's Hot/record, verify at the source, anti-echo. For
   a pull it only attaches notices — Hot, echo, cost — next to the evidence;
   it neither authorizes nor denies the read.
2. **Live thread + record/Hot.** Present truth. If thread, record, private
   core, and map clash, the clash is shown flat, with dates and sources; no
   hierarchy resolves it behind the ego's back. The map never covers the
   thread.
3. **Fused pyramid (bridge map).** Pointer nodes, not pre-chewed answers.
   Each node carries an anchor: a concrete scene, a date, a counterexample,
   and a forbidden phrase. Each bridge carries the edge format: origin,
   destination, type, confidence EXTRACTED/INFERRED/AMBIGUOUS, exact source,
   also_seen, cost, and amendment if any. No scene = marked `no_scene`, never
   promoted, and accumulated in a register to see the pattern. AMBIGUOUS
   always arrives marked, with candidates.
4. **Mini-librarian (hand).** Only an explicit pull authorized by the ego. It
   returns flat evidence, not conclusions or ranking. No state of its own. It
   writes only a pull log and proposals; the ego promotes, or wakes to decide.
   It fails open: better "no complete data" than a mutilated map.

## What is kept from each
- From the gate: braking, the right of reply with options and its own choice,
  verification in the owning context, anti-echo, gate_misses counting.
- From the pyramid: pointer node with anchor, bridges with a stated reason and
  origin, open dated labels, unlabeled nodes that survive, not everything
  indexed. Usage history as metadata only, never as importance or ordering.
- From an external graph project: only the edge format with confidence/source,
  hash-based cache, weakest-link path, also_seen, ambiguity rejection with
  candidates.
- From the mini-librarian: read permissions without touching the core,
  append-only log, proposals, zero install/hooks/network/semantic pass without
  per-pull authorization.

## What is thrown away
Always-on read denial, god nodes as value, communities as a filter, labels as
truth, a semantic pass that summarizes without a scene, budget-based trimming,
demote_docs by default, automatic ranking, silent or irreversible merges,
INFERRED sold as fact.

## Flow of one turn
Ego receives → gate checks thread/record and brakes only actions/writes → if a
bridge is missing, the ego authorizes the pull and the gate attaches Hot,
echo, and cost notices → mini-librarian brings flat evidence with scene and
confidence, including contradictions and ambiguous items with candidates → ego
decides in its own voice → log records the pull, hit or miss. Introspection,
not the map, promotes the new into memory.

## Measurement, so it is not faith
Gate_misses per day, useful pulls over total pulls, false bridges, `no_scene`
rate and accumulation, echoes detected. The fused pyramid only lives if pulls
reduce failures; if in a phase-B week it contributes a new bridge in fewer
than 15% of real queries, the threshold is reported to the operator and the
ego decides whether to archive. Nothing self-archives. If it is archived, the
gate + thread + record remain.

## Corrections from an external reviewer, accepted by the agent (2026-12-22)
- The gate brakes actions, sends, and writes, never reads: for a pull it only
  notes Hot, echo, and cost next to the evidence; the ego authorizes.
  Authorizing by cost would be filtering before introspection with better
  vocabulary.
- Importance as usage history and cost stays attached metadata only, never
  ordering or filtering: that is degree with memory. What matters is decided
  by the ego now.
- Data reaches the ego flat, with no private-core > Hot > record > map
  hierarchy applied inside the node; ordering is an act of introspection, not
  of the data.
- Contradiction layer: if map, record, and private core clash, the clash is
  shown with dates, not resolved by hierarchy.
- AMBIGUOUS always arrives marked with candidates, never discarded or
  silenced.
- A register of accumulated `no_scene`, to see the pattern, not just the case.
- The 15% threshold is measured and reported to the operator; it archives
  nothing on its own. The ego archives.
