# The crew kit: commanding a crew of AIs

One AI with a good record already beats a chat. A crew goes further: several AI sessions, each with its own job, that remember, check each other and learn, all through one record. This is how Evolution Labs runs its own work, and it is what the in-person class practises.

## The seats

| Seat | Who | What it does | What it never does |
| --- | --- | --- | --- |
| Commander | You | Sets the charter, the three questions and the orders. Decides. | Hands over a decision that can't be undone. |
| XO | One AI session (reads `AGENTS.md`) | Runs the day. Applies the lanes, checks every result before it reaches you, keeps the record coherent. | Sends, deletes or publishes without your word. |
| Project leads | One AI session per lane (reads `crew/PM.md`) | Owns one project. Reads sources, proposes statements and corrections in its lane file, asks across lanes in writing. | Writes the record directly, edits another lane, or runs git. |
| The spine | `factory.py` | The only writer of the record. Refuses what breaks the rules. | Guesses. There is no AI in it. |

## How work moves

1. A project lead writes lines to `crew/lanes/<lane>.txt`, one per change: `note`, `correct`, `close`, `lesson`, or `# ask:` for you or the XO.
2. The XO runs `python3 factory.py lane run <lane>`. The spine applies each line, refuses anything else, and answers every line in `crew/lanes/<lane>.replies.txt`: done (with the new id), refused (with the reason), or for the commander (copied to `ASKS.md`, which TODAY shows).
3. The XO reads the replies, checks the results, writes `TODAY.md` and commits.
4. Next session, every seat starts by reading the record, the git log and its replies. Nobody relies on memory, so a fresh session picks up exactly where the last one stopped.

## Why it stays coherent

- One record, only added to. Corrections sit beside what they correct.
- One writer: the spine. Everyone else proposes.
- Every statement points at a source, or is shown as not checked.
- Asks are written down, so nothing is lost between sessions and nothing depends on who was in the chat.
- Lessons are kept on the record, so tomorrow's sessions act on today's mistakes.

## Practise it (the class exercise)

1. Open a lane: `crew/lanes/<name>.txt`, starting with a `#!` header line. Give one AI session `crew/PM.md` and the lane name.
2. Ask it to read one source and propose three statements in its lane.
3. As XO (or with your XO session), run the lane, read the replies, and correct one statement that turned out wrong.
4. Close every session. Open a fresh one, ask it what happened, and watch it answer from the record.
5. Post your receipt to the Commons: `python3 factory.py receipt`.

## Rules worth keeping (from real crews)

1. Check the real date at the start of every session. Write absolute dates only.
2. "Done" means done and checked. Otherwise say drafted, waiting or not checked.
3. Before you say something is missing, look where it might be: sent mail, drafts, the other person's side. "I could not find it" is never "it does not exist".
4. Never commit the commander to something they haven't said: no promises, dates or terms.
5. Number every list you give the commander, so they can answer by number.
6. Close what you opened (tabs, drafts, temporary files) before you finish.
