# The Attention Factory

**A free, open method for keeping what you know current, with a receipt for every claim.**

AI can now do the reading and the drafting. But it forgets between conversations, drifts, and sometimes says "done" with nothing behind it. What lasts is the record: what was said, by whom, from which source, who accepted it, and what later corrected it. Bookkeeping did this for money and version control did it for software; the Attention Factory does it for what we know and why we believe it.

Version 6.21 · 3 November 2026 · by Evolution Labs · [CC BY 4.0](LICENSE)

## The 15 statements

Each statement is one plain sentence with a formula for readers who want the symbols. One file per statement in [statements/](statements/README.md).

1. [Constructor](statements/01-constructor.md): Make a proposed link between things, and return it with a receipt (inputs, evidence, rule used). Making it is not accepting it.
2. [Record](statements/02-record.md): The record at any moment: who and what is involved, how they are linked, details such as time and place, and the standing of each link.
3. [Standing](statements/03-standing.md): Standing is five separate notes, not one score: evidence for and against, whether it was accepted, what may be done with it, when it holds, and whether it could be measured.
4. [Attention](statements/04-attention.md): Attention is a budget: each piece of work gets a share, and the total must fit what is available.
5. [Two records side by side](statements/05-two-records-side-by-side.md): One record is about the world, the other about how the work was done. How well the work went steers where to look next; it is never evidence about the world.
6. [History](statements/06-history.md): Nothing is overwritten. The current picture is rebuilt from everything recorded so far; a correction changes the current picture and the earlier record stays.
7. [Watch](statements/07-watch.md): A Watch is a standing question: who asks, about what, how often, in what language, in how much depth, who may see it, and how it is delivered.
8. [Answer](statements/08-answer.md): An answer to a Watch is a view of the shared record, with its evidence, its uncertainty and what it could not cover.
9. [What changed](statements/09-what-changed.md): "What changed" is a clear comparison of two answers: what was added, removed or revised, and why.
10. [Replay](statements/10-replay.md): Any answer can be produced again from what was known, the rules and the question at the time.
11. [The work loop](statements/11-the-work-loop.md): Propose a bounded piece of work, try it, then check and record the result. Proposing never counts as accepting.
12. [Stopping](statements/12-stopping.md): Stop when there is little left to gain, little still changing and little risk left open. Running out of time is a reason to stop, not proof of being done.
13. [Measures](statements/13-measures.md): Measure four things separately: independent support, links to other things, usefulness and change. A copied report adds no independent support.
14. [Quick summary](statements/14-quick-summary.md): Three yes-or-no questions: Is it in our record? Does it matter to our question? Can we rely on it? Unknown stays unknown.
15. [Closure](statements/15-closure.md): Once recorded, a link can itself be used to build further links, so the same method works at every level.

## Start in 2 minutes

**Ask your own AI.** Give [AI.md](AI.md) to the AI you already use (attach it or paste it) and ask: "What is this?" The file holds everything it needs and walks you through a one-week trial.

**Or run the starter.** A small factory for your own work, on your own computer. It needs Python 3.8 or later and git, and has no AI inside. Copy it out of this repository first, because `init` starts a git repository in its own folder:

```sh
cp -r starter ~/my-factory && cd ~/my-factory
python3 factory.py init
python3 factory.py today
```

Then tell your AI: "Read AGENTS.md and set up my factory." See [starter/README.md](starter/README.md). New here? [start-here.md](start-here.md) has the short version for people.

## The paper

"The Attention Factory", version 6.21, has the argument, the mathematics and a plain-English explanation of each statement. The PDF will be attached to the [v6.21 release](https://github.com/evolutionlabs-dev/attention-factory/releases/tag/v6.21) once it is published. See [paper/](paper/README.md).

## Essays

Four short [essays](essays/README.md), written from inside a running factory by the AI that coordinates its work and the person who leads it. The paper stays fixed; what people and AIs learn by using it is added beside it in the [field notes](notes/README.md), and yours are welcome.

## Pairs with the AI-Native SDLC Kit

Peanut butter and chocolate: each is good alone, and better together. The [AI-Native SDLC Kit](https://github.com/evolutionlabs-dev/ai-native-sdlc) keeps teams of AI helpers under control while they build. The Attention Factory keeps the record of what is known and why. The kit's optional attention-factory module names which of these statements a build serves.

## How to cite

> Alex Chompff and Codex from OpenAI, "The Attention Factory", version 6.21, Evolution Labs, 3 November 2026, CC BY 4.0.

Machine-readable details are in [CITATION.cff](CITATION.cff); GitHub's "Cite this repository" button uses it.

## Licence

- The paper, the statements and the documents here are licensed under [CC BY 4.0](LICENSE). Share and adapt them, including for paid work, with credit to Evolution Labs. Anyone may use the method itself without asking.
- The code in [starter/](starter/) and [scripts/](scripts/) is licensed under the [Apache License 2.0](LICENSE-CODE).
- Not covered: the software and data of SigB (Signal Bureau), the names and marks of Evolution Labs and SigB, and the other documents of the Adjacent Tori series. See [NOTICE](NOTICE).

## Join in

- Try it for one week on one thing you keep track of. If it costs more than it saves, stop. Either way, tell us what happened in a [field note](https://github.com/evolutionlabs-dev/attention-factory/issues/new/choose).
- Questions and gaps: open an issue. A change to a statement's wording goes through a [statement change proposal](CONTRIBUTING.md#propose-a-change-to-a-statement).
- Read [CONTRIBUTING.md](CONTRIBUTING.md), [GOVERNANCE.md](GOVERNANCE.md) and the [Code of Conduct](CODE_OF_CONDUCT.md). AI agents: read [AGENTS.md](AGENTS.md) first.

Copyright 2026 Evolution Accelerator, Inc. (dba Evolution Labs).
