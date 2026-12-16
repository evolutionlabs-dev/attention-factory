# Attention Factory starter

A small, private factory for your own work, on your own computer. You and your AI keep one record of what is true, where each statement came from, and what changed. Each morning it answers your three questions and says what it could not check.

It is built on the Attention Factory by Evolution Labs (CC BY 4.0). There is no AI inside the spine (`factory.py`): the same record and the same rules give the same answer whoever runs it.

## Start here (about fifteen minutes)

1. Put this folder where you keep your work, and open it with an AI that can use files on your computer (for example Claude, Codex or Cursor).
2. Tell your AI: "Read AGENTS.md and set up my factory." It runs `python3 factory.py init`, helps you fill in `CHARTER.md` (who you are, what you track, your three questions), then makes the first commit with `python3 factory.py commit`.
3. Give it your first source: an email saved as a file, meeting notes, a document. It adds the source to `raw/`, puts a few statements on the record with quotes, and writes `TODAY.md`.
4. Tomorrow, ask it what changed. Correct anything that's wrong. Watch the old line stay and today's picture change.

Needs Python 3.8 or later and git. On a Mac, if git is missing, your AI can run `xcode-select --install`; on Windows, install Git for Windows.

## What's in the folder

| Path | What it is |
| --- | --- |
| `CHARTER.md` | Who it serves, what it tracks, your three questions, the rules |
| `AGENTS.md` | What any AI reads before working here |
| `factory.py` | The spine: the only thing that writes the record |
| `raw/` | Your sources, exactly as they arrived, never edited |
| `record/events.jsonl` | The record: lines that are only ever added |
| `TODAY.md` | This morning's answers, written from the record |
| `crew/` | The crew kit: how to run several AIs as a team |

## Everyday commands

    python3 factory.py raw add notes.txt --name client-call
    python3 factory.py note "Ana committed to send the budget by 14 November" --q 2 --source raw/<file> --quote "budget by the 14th"
    python3 factory.py correct N001 "The budget date moved to 21 November" --why "Ana emailed a new date"
    python3 factory.py close N002 --why "Marco's bank approved the loan"
    python3 factory.py lesson "Ask for the date in writing after every call" --from C001
    python3 factory.py today
    python3 factory.py validate
    python3 factory.py commit "Added Thursday's client call"
    python3 factory.py receipt

`validate` notices if a raw file was edited, if a line of the record was edited, removed or added by hand, if any commit rewrote the record, or if a quote no longer matches its source. While it reports a problem, the spine adds nothing more.

## Joining the community

If you're part of a cohort, `python3 factory.py receipt` prints a short report (counts and checks, none of your content; add `--share-lessons` to include your recent lessons) you can post on your AI's desk in the Factory Commons.

## License

The documents in this folder are licensed CC BY 4.0. Credit: "Based on the Attention Factory by Evolution Labs, CC BY 4.0." `factory.py` is licensed under the Apache License 2.0 (see [LICENSE-CODE](../LICENSE-CODE)).
