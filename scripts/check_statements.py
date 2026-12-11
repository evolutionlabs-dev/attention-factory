#!/usr/bin/env python3
"""Check that the 15 statements agree everywhere they appear.

Compares statements/statements.json with statements/NN-slug.md, the table in
statements/README.md and the numbered list in the root README.md.
Standard library only. Exit code 0 when all agree, 1 otherwise.

    python3 scripts/check_statements.py
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
STATEMENTS = ROOT / "statements"
FIELDS = ("number", "slug", "name", "sentence", "formula")


def main():
    problems = []

    def problem(msg):
        problems.append(msg)

    try:
        data = json.loads((STATEMENTS / "statements.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print("FAIL statements/statements.json: %s" % exc)
        return 1

    if not isinstance(data, list) or len(data) != 15:
        problem("statements.json must be a list of 15 statements")
        data = data if isinstance(data, list) else []
    for i, s in enumerate(data, start=1):
        missing = [f for f in FIELDS if f not in s]
        if missing:
            problem("statement %d in statements.json is missing %s" % (i, ", ".join(missing)))
            continue
        if s["number"] != i:
            problem("statements.json entry %d has number %r" % (i, s["number"]))
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", s["slug"]):
            problem("statement %d has a bad slug %r" % (i, s["slug"]))
        if not s["formula"].startswith("EQ-"):
            problem("statement %d formula does not start with EQ-" % i)
        if "label" in s and not s["formula"].startswith(s["label"] + " "):
            problem("statement %d label %r does not open its formula" % (i, s["label"]))

    good = [s for s in data if all(f in s for f in FIELDS)]
    expected = {"%02d-%s.md" % (s["number"], s["slug"]) for s in good}
    found = {p.name for p in STATEMENTS.glob("[0-9][0-9]-*.md")}
    for name in sorted(found - expected):
        problem("statements/%s is not in statements.json" % name)
    for name in sorted(expected - found):
        problem("statements/%s is missing" % name)

    index = (STATEMENTS / "README.md").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    for s in good:
        n, fname = s["number"], "%02d-%s.md" % (s["number"], s["slug"])
        path = STATEMENTS / fname
        if path.exists():
            text = path.read_text(encoding="utf-8")
            lines = text.split("\n")
            if lines[0] != "# %d. %s" % (n, s["name"]):
                problem("%s: first line should be '# %d. %s'" % (fname, n, s["name"]))
            if "> %s" % s["sentence"] not in lines:
                problem("%s: plain sentence differs from statements.json" % fname)
            blocks = re.findall(r"```text\n(.*?)\n```", text, flags=re.S)
            if blocks != [s["formula"]]:
                problem("%s: formula block differs from statements.json" % fname)
        row = "| %d | [%s](%s) | %s |" % (n, s["name"], fname, s["sentence"])
        if row not in index:
            problem("statements/README.md: row %d differs from statements.json" % n)
        item = "%d. [%s](statements/%s): %s" % (n, s["name"], fname, s["sentence"])
        if item not in readme.split("\n"):
            problem("README.md: list item %d differs from statements.json" % n)

    if problems:
        for p in problems:
            print("FAIL " + p)
        print("%d problem(s) found." % len(problems))
        return 1
    print("OK: 15 statements agree across statements.json, statements/*.md, statements/README.md and README.md.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
