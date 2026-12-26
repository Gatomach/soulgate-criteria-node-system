# Node schema — inactive draft

Node types:
- memory
- skill
- knowledge
- context
- topic
- decision
- correction

Minimum fields:
- id
- type
- title
- source
- date
- status: open | closed | slow
- bridges: ids of related nodes
- short_route: how to get there without loading all the context
- confidence
- review

Reading rule:
- Follow the right branch; do not open every neighbor by default.
- Prefer bridges that connect old topics with new ones.
- If a node requires loading too much, create an index or bridge summary
  before using it.
