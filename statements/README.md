# The 15 statements

These are the fifteen public statements of the Attention Factory, from the paper "The Attention Factory", version 6.21 (3 November 2026). The plain sentence comes first; the symbols are for readers who want them. A receipt shows where a statement came from, not that it is right, which is why accepting is always a separate, recorded step.

| # | Statement | Plain sentence | Formula |
| --- | --- | --- | --- |
| 1 | [Constructor](01-constructor.md) | Make a proposed link between things, and return it with a receipt (inputs, evidence, rule used). Making it is not accepting it. | `EQ-CONSTRUCTOR` |
| 2 | [Record](02-record.md) | The record at any moment: who and what is involved, how they are linked, details such as time and place, and the standing of each link. | `EQ-HYPERGRAPH` |
| 3 | [Standing](03-standing.md) | Standing is five separate notes, not one score: evidence for and against, whether it was accepted, what may be done with it, when it holds, and whether it could be measured. | `EQ-STATUS` |
| 4 | [Attention](04-attention.md) | Attention is a budget: each piece of work gets a share, and the total must fit what is available. | `EQ-ATTENTION` |
| 5 | [Two records side by side](05-two-records-side-by-side.md) | One record is about the world, the other about how the work was done. How well the work went steers where to look next; it is never evidence about the world. | `EQ-ADJACENCY` |
| 6 | [History](06-history.md) | Nothing is overwritten. The current picture is rebuilt from everything recorded so far; a correction changes the current picture and the earlier record stays. | `EQ-HISTORY` |
| 7 | [Watch](07-watch.md) | A Watch is a standing question: who asks, about what, how often, in what language, in how much depth, who may see it, and how it is delivered. | `EQ-WATCH` |
| 8 | [Answer](08-answer.md) | An answer to a Watch is a view of the shared record, with its evidence, its uncertainty and what it could not cover. | `EQ-OUTPUT` |
| 9 | [What changed](09-what-changed.md) | "What changed" is a clear comparison of two answers: what was added, removed or revised, and why. | `EQ-DELTA` |
| 10 | [Replay](10-replay.md) | Any answer can be produced again from what was known, the rules and the question at the time. | `EQ-REPLAY` |
| 11 | [The work loop](11-the-work-loop.md) | Propose a bounded piece of work, try it, then check and record the result. Proposing never counts as accepting. | `EQ-EXPANSION` |
| 12 | [Stopping](12-stopping.md) | Stop when there is little left to gain, little still changing and little risk left open. Running out of time is a reason to stop, not proof of being done. | `EQ-STOP` |
| 13 | [Measures](13-measures.md) | Measure four things separately: independent support, links to other things, usefulness and change. A copied report adds no independent support. | `EQ-MEASURES` |
| 14 | [Quick summary](14-quick-summary.md) | Three yes-or-no questions: Is it in our record? Does it matter to our question? Can we rely on it? Unknown stays unknown. | `EQ-BOUNDARY` |
| 15 | [Closure](15-closure.md) | Once recorded, a link can itself be used to build further links, so the same method works at every level. | `EQ-CLOSURE` |

Each file holds the name, the plain sentence and the formula, exactly as published in version 6.21. The same data is in [statements.json](statements.json) for tools and AI readers. `python3 scripts/check_statements.py` checks that the files, the JSON and the root README agree.

An underscore marks a subscript. The full definitions, the symbols and the reasoning are in the paper ([paper/](../paper/README.md)).

Copyright 2026 Evolution Accelerator, Inc. (dba Evolution Labs). Licensed under [CC BY 4.0](../LICENSE).
