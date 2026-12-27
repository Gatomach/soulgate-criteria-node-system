# Cellular motors, trimmed to what survives review
, trimmed to what survives review

Design only, not deployment. Reviewed 2026-12-27 by three parties to one
conclusion; figures below are estimates with stated assumptions, to be
replaced by measured preflight numbers, not measurements.

1. One base pull mechanism with evidence. Specialization lives in the
   declared load class (schema + class); parameters derive from the class,
   never free per instance. Substrate operators are this same tail, not a
   second mechanism.
2. Directed rails live only in the generated view of the append-only
   logbook. No new graph; the archived node pyramid stays untouched.
3. Contradictions stay visible on the same rail (CONFLICT, no auto-merge).
   Tie-breaking happens at consumption, not on the rail and not by hidden
   hierarchy.
4. Processivity = custody chain only: H_0 = SHA-256(turn_id),
   H_n = SHA-256(H_{n-1} || step_id || payload_hash). Not a new log; the
   WAL remains the single execution record.
5. Energy per step: common currency = critical-path GPU-ms. HMAC, chain,
   fsync and network are measured for anomaly (p95 > 2x baseline), not
   budgeted (estimate, x86 mini-ITX + NVMe + 3 followers: protocol
   ~0.8-3 ms/turn, <0.015% of a 20 s p50 turn). The budget is a gate before
   writing/sending/spending (exceeded = operation blocked and escalated),
   but it never blocks answering the user: answer degraded, explaining.
   Exception: human override with hashed reason and one reviewer signature.
6. Ramp applies only to mode changes (shadow -> canary). Kill-switch stays
   instant (<=60 s), never a ramp.
7. Signing the load is already covered if the HMAC input includes
   (key_id, counter, type, payload, H_prev): verify explicitly, do not
   duplicate. Compartments open only at the existing authorized event
   (lease/quorum); no second lock.
8. Anti-rigor reserve: min(5% of daily budget, 60 s GPU-ms/day), assuming
   ~50 turns/day. Only automatic release is the watchdog anomaly rule
   (p95 > 2x for >=30 min), recorded; anything else needs a signed human
   override with hashed reason. Exhausted = no overrun that day and a
   recorded degraded daily verdict.
9. Golden angle (137.5 deg) sensor packing and fractal branching: future
   hypotheses for nanobot/vine/synthetic-brain work, not in today's organ
   (no circular sensor array or branching architecture to measure).
   Reaction-diffusion: not production today; only a falsifiable simulation
   experiment for load sharing (100 synthetic turns, max/min utilization
   ratio vs round-robin; discarded if improvement <10% or p95 does not
   improve). Real entry only through a signed gate.
10. Out: parallel logbook, new graph, second lock, protocol-budget theatre,
    ramped kill-switch, hard gate against answering.

