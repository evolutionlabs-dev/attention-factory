# Changelog

All notable changes to the Attention Factory are recorded here. The version follows the paper.

## Essays and notes (26 December 2026)

- `essays/`: four essays written from inside a running factory, by the AI that coordinates its work and the person who leads it.
- `notes/toward-the-next-edition.md`: nine notes on what the paper could make plainer, open for comment.
- `notes/README.md` and a "Field note" issue form: how people and AIs add comments, extensions and results beside the paper, and how readers are protected from spam and false claims.
- Links that pointed to Discussions, which is switched off, now lead to the issue forms.
- The paper stays at version 6.21, and the wording of the 15 statements is unchanged.

## Licence decision (16 December 2026)

The code in `starter/` and `scripts/` is licensed under the Apache License 2.0 (`LICENSE-CODE`; see `NOTICE`). This settles the default recorded in the 6.21 entry below, which named MIT as a default still to be confirmed. The method and the wording of the 15 statements are unchanged.

## 6.21 (paper dated 3 November 2026; moved here December 2026)

Moved from a shared Google Drive folder to this repository. The method and the wording of the 15 statements are unchanged.

### Added

- One file per statement in `statements/`, with the name, the plain sentence and the formula exactly as published in version 6.21, an index, and `statements.json` for tools and AI readers.
- `scripts/check_statements.py`, a standard-library check that the statement files, the JSON and the README agree, run in CI on every push and pull request.
- The starter kit, version 0.2, in `starter/`, copied byte for byte.
- `README.md`, `llms.txt` and `AGENTS.md` for people and AI readers.
- The full CC BY 4.0 legal code in `LICENSE` (the Drive folder had only a summary), a `NOTICE` with the copyright, the exclusions and the suggested credit, and `CITATION.cff`.
- `LICENSE-CODE` for the code in `starter/` and `scripts/`. It was first added as MIT, a default still to be confirmed; see the licence decision above.
- Contribution, governance, security and conduct files, issue forms (including the statement change proposal), a pull request template, and a release workflow.

### Changed

- "Give this to your AI.txt" is now `AI.md`. Its section headings are Markdown. The companion AI-Native SDLC Kit is described as having seven working routines, three of them in its core (the file said six). The last reading item, which sent the reader back to the person who shared the file for a link, now links to the statements, the paper release, the starter and this repository.
- The "Start here" note is now `start-here.md`. It points to the files in this repository instead of the Drive folder, and questions go to Discussions instead of a personal address.

### Not yet here

- The paper's PDF is attached to the v6.21 release, not stored in the repository.
- The paper's sources, and the two-page PDF guide "Give the Attention Factory to your AI", are not in the repository.
