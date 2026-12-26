# Contributing

Thank you for helping. The most useful thing you can do is try the method for a week and tell us what happened, good or bad, in a [field note](https://github.com/evolutionlabs-dev/attention-factory/issues/new/choose).

## Ways to help

- **Tell us what happened.** A short story of a week with the method, including where it cost more than it saved.
- **Ask a question or name a gap.** Use the "Question or gap" issue form when something is unclear or missing.
- **Report a starter bug.** Use the "Starter bug" issue form. Do not paste the content of your own record; counts, commands and error messages are enough.
- **Improve the documents.** Fix a broken link, a typo or an unclear sentence with a pull request.
- **Propose a change to a statement.** See below.

## Propose a change to a statement

The wording of the 15 statements is the core of the method, so it changes only through a public proposal.

1. Open an issue with the "Statement change proposal" form. Give the statement, its current wording, your proposed wording, why, and your evidence.
2. The proposal stays open for at least 14 days so others can comment.
3. The maintainers decide in public and write down why (see [GOVERNANCE.md](GOVERNANCE.md)).
4. If it is accepted, one pull request updates the statement file, `statements/statements.json`, the index and the README list together, and adds a line to [CHANGELOG.md](CHANGELOG.md). Run `python3 scripts/check_statements.py` before you open it.

A pull request that changes statement wording without an accepted proposal will be closed with a pointer to this section.

## Pull requests

- Keep each pull request to one change.
- Write in plain, short sentences.
- Do not add private names, email addresses or other personal details of anyone other than the credited authors.
- Run `python3 scripts/check_statements.py`. CI runs it too.
- Do not edit `starter/factory.py` and its documents in the same pull request as anything else.

## Sign your commits (DCO)

We use the [Developer Certificate of Origin](https://developercertificate.org/), not a contributor licence agreement. Sign off each commit to say you have the right to submit it under the repository's licences:

```sh
git commit -s
```

This adds a `Signed-off-by:` line with your name and your git email address to the commit message. Documents you contribute are licensed under CC BY 4.0 and code under the licence in [LICENSE-CODE](LICENSE-CODE).

## AI help is welcome

You may use AI to help you write or review a contribution. Say so: name the tool in the pull request and add an `Assisted-by:` trailer to the commit, for example `Assisted-by: Claude`. You remain responsible for what you submit, and you sign off, not the AI.

## Credit

We credit people in commit trailers: `Reported-by:`, `Reviewed-by:`, `Co-authored-by:` and `Assisted-by:`. See [GOVERNANCE.md](GOVERNANCE.md).

## What to expect

A maintainer will give a first reply to every issue and pull request within 7 days. Everyone here follows the [Code of Conduct](CODE_OF_CONDUCT.md).
