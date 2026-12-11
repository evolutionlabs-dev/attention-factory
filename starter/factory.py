#!/usr/bin/env python3
"""The spine of an Attention Factory starter.

No AI in here. Same record, same rule, same bytes: anyone (or any AI) who runs
these commands on the same folder gets the same answer.

The record is record/events.jsonl. Lines are only ever added, and each line
carries the fingerprint of the line before it, so a line edited, removed or
slipped in by hand shows up in `validate`. A correction is a new line that
points at the old one; the old line stays. Sources live in raw/ exactly as they
arrived, with their fingerprints (SHA-256) on the record.

Python 3.8 or later, standard library only.

  python3 factory.py init
  python3 factory.py raw add <file> [--name <short-name>]
  python3 factory.py note "<statement>" [--q 1|2|3] [--source raw/<file>] [--quote "<words from the source>"]
  python3 factory.py correct <id> "<what is true now>" --why "<what was wrong or what changed>" [--source ...] [--quote ...]
  python3 factory.py close <id> --why "<why it no longer needs attention>"
  python3 factory.py lesson "<what to do differently>" [--from <id>]
  python3 factory.py today
  python3 factory.py validate
  python3 factory.py receipt [--share-lessons]
  python3 factory.py lane run <lane>
  python3 factory.py commit "<what changed and why>"
  python3 factory.py show <id>

Built on the Attention Factory by Evolution Labs (CC BY 4.0).
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
EVENTS = os.path.join(ROOT, "record", "events.jsonl")
RAW = os.path.join(ROOT, "raw")
LANES = os.path.join(ROOT, "crew", "lanes")
ASKS = os.path.join(ROOT, "ASKS.md")
VERSION = "starter-0.2"


class Refused(Exception):
    """The spine said no. The message says why."""


# ---------- small helpers ----------

def now():
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)


def iso(t):
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def parse(s):
    return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)


def local(s):
    return parse(s).astimezone().strftime("%a %d %b %Y, %H:%M %Z").strip()


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(path):
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


def norm(text):
    return re.sub(r"\s+", " ", text).strip().lower()


def record_lines():
    """The record's lines as stored (text), without blank lines."""
    if not os.path.exists(EVENTS):
        raise Refused("no record here yet. Run: python3 factory.py init")
    with open(EVENTS, encoding="utf-8") as f:
        return [l.rstrip("\n") for l in f if l.strip()]


def read_events():
    out = []
    for n, line in enumerate(record_lines(), 1):
        try:
            out.append(json.loads(line))
        except ValueError:
            raise Refused("record line %d is not valid JSON; run validate" % n)
    return out


def append(event):
    lines = record_lines()
    event = dict(event)
    event.setdefault("at", iso(now()))
    event["prev"] = sha256_bytes(lines[-1].encode("utf-8")) if lines else ""
    with open(EVENTS, "a", encoding="utf-8") as f:
        f.write(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n")
    return event


def next_id(events, prefix):
    n = sum(1 for e in events if str(e.get("id", "")).startswith(prefix)) + 1
    return "%s%03d" % (prefix, n)


def by_id(events):
    return {e["id"]: e for e in events if "id" in e}


def safe_source(source):
    if not source:
        return None
    full = os.path.realpath(os.path.join(ROOT, source))
    if not full.startswith(os.path.realpath(RAW) + os.sep) or not os.path.isfile(full):
        raise Refused("a source must be a file inside raw/ (got %s)" % source)
    return rel(full)


def check_quote(source, quote):
    """A statement with a quote is admitted only if those words are in the source, once."""
    if not source:
        raise Refused("--quote needs --source raw/<file>")
    source = safe_source(source)
    if len(quote.strip()) < 8:
        raise Refused("quote at least 8 characters, so it points at one place")
    with open(os.path.join(ROOT, source), encoding="utf-8", errors="replace") as f:
        text = norm(f.read())
    hits = text.count(norm(quote))
    if hits == 0:
        raise Refused("those words are not in %s. Quote the source exactly (case and spacing don't matter)." % source)
    if hits > 1:
        raise Refused("those words appear %d times in %s. Quote a longer piece so it points at one place." % (hits, source))
    return source


def state(events):
    """Fold the record into what stands now. Nothing is deleted; we only compute."""
    items = {}
    for e in events:
        t = e.get("type")
        if t == "note":
            items[e["id"]] = {"line": e, "status": "open", "history": []}
        elif t in ("correction", "close"):
            target = items.get(e.get("target"))
            if target is None:
                continue
            target["history"].append(e)
            if t == "close":
                target["status"] = "closed"
            else:
                if target["status"] != "closed":
                    target["status"] = "corrected"
                target["current"] = e
    return items


def resolve_target(events, ident):
    """Accept a note id (N001) or one of its correction ids (C001); return the note id."""
    items = state(events)
    if ident in items:
        return ident, items
    e = by_id(events).get(ident)
    if e and e.get("type") == "correction" and e.get("target") in items:
        return e["target"], items
    raise Refused("no statement %s on the record (use the N id, or the C id of one of its corrections)" % ident)


def git_available():
    return shutil.which("git") is not None and os.path.isdir(os.path.join(ROOT, ".git"))


def git(*args):
    return subprocess.run(["git", "-C", ROOT] + list(args), capture_output=True, text=True)


def guard():
    """Refuse to add to a factory that fails validate: fix first, then carry on."""
    problems, _ = validate(quiet=True)
    if problems:
        raise Refused("validate found a problem, so nothing more is added until it's fixed:\n  " + "\n  ".join(problems))


# ---------- commands ----------

def cmd_init(a):
    os.makedirs(os.path.join(ROOT, "record"), exist_ok=True)
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(LANES, exist_ok=True)
    keep = os.path.join(RAW, ".keep")
    if not os.path.exists(keep):
        open(keep, "w").close()
    if not os.path.exists(EVENTS):
        with open(EVENTS, "w", encoding="utf-8") as f:
            f.write(json.dumps({"type": "genesis", "at": iso(now()), "spine": VERSION, "prev": ""}, sort_keys=True) + "\n")
        print("Record started: record/events.jsonl")
    else:
        print("Record already exists; nothing overwritten.")
    if shutil.which("git") and not os.path.isdir(os.path.join(ROOT, ".git")):
        r = subprocess.run(["git", "init", "-q", ROOT], capture_output=True, text=True)
        print("git repository started (on this computer only, no remote)." if r.returncode == 0 else "git init failed: " + r.stderr.strip())
    elif not shutil.which("git"):
        print("git is not installed. Install it so every change is kept (Mac: xcode-select --install; Windows: Git for Windows).")
    if git_available() and not git("config", "user.name").stdout.strip():
        print("git needs a name and email once: git config user.name \"Your Name\" and git config user.email you@example.com")
    print("Next: fill in CHARTER.md, then run: python3 factory.py commit \"Started my factory\"")


def cmd_raw_add(a, by="you"):
    guard()
    src = os.path.abspath(a.file)
    if not os.path.isfile(src):
        raise Refused("no such file: " + a.file)
    base = a.name or os.path.basename(src)
    ext = os.path.splitext(src)[1]
    if a.name and ext and not base.endswith(ext):
        base += ext
    base = re.sub(r"[^A-Za-z0-9._-]+", "-", base).strip("-") or "source"
    dest = os.path.join(RAW, "%s-%s" % (now().strftime("%Y%m%d-%H%M%S"), base))
    if os.path.exists(dest):
        raise Refused("raw files are never overwritten: " + rel(dest))
    shutil.copy2(src, dest)
    os.chmod(dest, 0o444)
    events = read_events()
    e = append({"type": "raw", "id": next_id(events, "R"), "path": rel(dest), "sha256": sha256_file(dest),
                "from": os.path.basename(src), "by": by})
    print("%s  %s  (fingerprint %s)" % (e["id"], e["path"], e["sha256"][:12]))
    return e


def cmd_note(a, by="you"):
    guard()
    events = read_events()
    source = check_quote(a.source, a.quote) if a.quote else safe_source(a.source)
    e = {"type": "note", "id": next_id(events, "N"), "text": a.text.strip(), "by": by}
    if not e["text"]:
        raise Refused("say what the statement is")
    if a.q:
        e["q"] = a.q
    if source:
        e["source"] = source
    if a.quote:
        e["quote"] = a.quote
    e = append(e)
    print("%s  %s%s" % (e["id"], e["text"], "" if a.quote else "   [no source quoted]"))
    return e


def cmd_correct(a, by="you"):
    guard()
    events = read_events()
    target, items = resolve_target(events, a.id)
    if items[target]["status"] == "closed":
        raise Refused("%s is closed. Add a new note instead." % target)
    if not a.why.strip():
        raise Refused("say what was wrong or what changed (--why)")
    source = check_quote(a.source, a.quote) if a.quote else safe_source(a.source)
    e = {"type": "correction", "id": next_id(events, "C"), "target": target, "text": a.text.strip(),
         "why": a.why.strip(), "by": by}
    if source:
        e["source"] = source
    if a.quote:
        e["quote"] = a.quote
    e = append(e)
    print("%s corrects %s. The old line stays on the record." % (e["id"], target))
    return e


def cmd_close(a, by="you"):
    guard()
    events = read_events()
    target, items = resolve_target(events, a.id)
    if items[target]["status"] == "closed":
        raise Refused("%s is already closed" % target)
    if not a.why.strip():
        raise Refused("say why it no longer needs attention (--why)")
    e = append({"type": "close", "id": next_id(events, "X"), "target": target, "why": a.why.strip(), "by": by})
    print("%s closes %s." % (e["id"], target))
    return e


def cmd_lesson(a, by="you"):
    guard()
    events = read_events()
    if a.from_ and a.from_ not in by_id(events):
        raise Refused("no entry %s on the record" % a.from_)
    if not a.text.strip():
        raise Refused("say what the lesson is")
    e = {"type": "lesson", "id": next_id(events, "L"), "text": a.text.strip(), "by": by}
    if a.from_:
        e["from"] = a.from_
    e = append(e)
    print("%s  %s" % (e["id"], e["text"]))
    return e


def charter_questions():
    path = os.path.join(ROOT, "CHARTER.md")
    qs = []
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            text = f.read()
        m = re.search(r"##\s*My three questions(.*?)(\n##\s|\Z)", text, re.S | re.I)
        if m:
            for line in m.group(1).splitlines():
                mm = re.match(r"\s*(\d)\.\s+(.*\S)", line)
                if mm and not mm.group(2).startswith("("):
                    qs.append(mm.group(2))
    return qs[:3]


def open_asks():
    if not os.path.exists(ASKS):
        return []
    with open(ASKS, encoding="utf-8") as f:
        return [l.strip() for l in f if l.strip().startswith("- ")]


def cmd_today(a):
    problems, _ = validate(quiet=True)
    events = read_events()
    items = state(events)
    t = now()
    qs = charter_questions()
    last_idx = max([i for i, e in enumerate(events) if e.get("type") == "today"], default=-1)
    since = last_idx >= 0
    lines = ["# TODAY", "", "Written by the spine on %s from the record. Each line shows its id. "
             "\"No source quoted\" means nobody has pointed to where it came from yet." % local(iso(t)), ""]
    if problems:
        lines += ["> **Stop: validate found a problem.** Don't trust this page until it's fixed.", ">"]
        lines += ["> - " + p for p in problems] + [""]

    def fmt(item):
        cur = item.get("current") or item["line"]
        tail = "" if cur.get("quote") else " (no source quoted)"
        if item["status"] == "corrected":
            return "- %s [%s, updated by %s; before: %s]%s" % (cur["text"], item["line"]["id"], cur["id"], item["line"]["text"], tail)
        return "- %s [%s]%s" % (cur["text"], item["line"]["id"], tail)

    open_items = [i for i in items.values() if i["status"] != "closed"]
    if qs:
        for n, q in enumerate(qs, 1):
            lines += ["## %d. %s" % (n, q), ""]
            rows = [fmt(i) for i in open_items if str(i["line"].get("q")) == str(n)]
            lines += rows or ["- Nothing on the record answers this yet."]
            lines.append("")
        other = [fmt(i) for i in open_items if str(i["line"].get("q")) not in ("1", "2", "3")]
        if other:
            lines += ["## Also on the record", ""] + other + [""]
    else:
        lines += ["## On the record", "", "(Add your three questions to CHARTER.md to group these.)", ""]
        lines += [fmt(i) for i in open_items] or ["- Nothing yet."]
        lines.append("")

    changed = [e for e in events[last_idx + 1:] if e.get("type") in ("note", "correction", "close", "raw", "lesson")]
    lines += ["## What changed since the last TODAY" + ("" if since else " (first one)"), ""]
    words = {"note": "New", "correction": "Updated", "close": "Closed", "raw": "New source", "lesson": "Lesson"}
    for e in changed:
        if e["type"] == "note":
            lines.append("- New: %s [%s]" % (e["text"], e["id"]))
        elif e["type"] == "correction":
            lines.append("- Updated %s: %s (why: %s)" % (e["target"], e["text"], e["why"]))
        elif e["type"] == "close":
            lines.append("- Closed %s: %s" % (e["target"], e["why"]))
        elif e["type"] == "raw":
            lines.append("- New source: %s" % e["path"])
        else:
            lines.append("- %s: %s [%s]" % (words[e["type"]], e["text"], e["id"]))
    if not changed:
        lines.append("- Nothing.")
    unsourced = [i for i in open_items if not (i.get("current") or i["line"]).get("quote")]
    lines += ["", "## Not yet sourced", ""]
    lines += (["- %d open statement(s) have no source quoted: %s" % (len(unsourced), ", ".join(i["line"]["id"] for i in unsourced))]
              if unsourced else ["- Every open statement quotes its source. (A quote shows where a statement came from; it doesn't prove it.)"])
    asks = open_asks()
    if asks:
        lines += ["", "## Questions waiting for you", ""] + asks
    lessons = [e for e in events if e.get("type") == "lesson"]
    if lessons:
        lines += ["", "## Lessons kept", ""] + ["- %s [%s]" % (e["text"], e["id"]) for e in lessons[-5:]]
    lines.append("")
    with open(os.path.join(ROOT, "TODAY.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    if not problems:
        append({"type": "today", "id": next_id(events, "T"), "open": len(open_items), "changed": len(changed)})
    print("TODAY.md written: %d open, %d changed since the last one, %d not yet sourced.%s" % (
        len(open_items), len(changed), len(unsourced), "  WARNING: validate found problems." if problems else ""))


def validate(quiet=False):
    problems, notes = [], []
    lines = record_lines()
    events = []
    for n, line in enumerate(lines, 1):
        try:
            events.append(json.loads(line))
        except ValueError:
            problems.append("record line %d is not valid JSON" % n)
            events.append({})
    for n in range(1, len(lines)):
        want = sha256_bytes(lines[n - 1].encode("utf-8"))
        if events[n].get("prev") != want:
            problems.append("record line %d doesn't follow line %d: a line was edited, removed or added by hand" % (n + 1, n))
            break
    ids = [e["id"] for e in events if "id" in e]
    dupes = sorted(set(i for i in ids if ids.count(i) > 1))
    if dupes:
        problems.append("ids used twice: " + ", ".join(dupes))
    known = set(ids)
    for e in events:
        if e.get("type") in ("correction", "close") and e.get("target") not in known:
            problems.append("%s points at %s, which is not on the record" % (e.get("id"), e.get("target")))
    recorded = {}
    for e in events:
        if e.get("type") == "raw":
            recorded[e.get("path")] = e.get("sha256")
            p = os.path.join(ROOT, e.get("path", ""))
            if not os.path.isfile(p):
                problems.append("%s is on the record but missing from raw/" % e.get("path"))
            elif sha256_file(p) != e.get("sha256"):
                problems.append("%s was changed after it was recorded (raw files are never edited)" % e.get("path"))
    if os.path.isdir(RAW):
        for name in sorted(os.listdir(RAW)):
            if not name.startswith(".") and "raw/" + name not in recorded:
                notes.append("raw/%s is not on the record; add sources with `raw add`" % name)
    for e in events:
        if e.get("quote") and e.get("source"):
            p = os.path.join(ROOT, e["source"])
            if os.path.isfile(p):
                with open(p, encoding="utf-8", errors="replace") as f:
                    if norm(e["quote"]) not in norm(f.read()):
                        problems.append("%s quotes words no longer found in %s" % (e["id"], e["source"]))
    if git_available():
        log = git("log", "--format=%H", "--reverse", "--", "record/events.jsonl")
        shas = [s for s in log.stdout.split() if s]
        prev_text = ""
        for s in shas:
            show = git("show", "%s:record/events.jsonl" % s)
            text = show.stdout if show.returncode == 0 else ""
            if not text.startswith(prev_text):
                problems.append("commit %s rewrote the record instead of adding to it" % s[:7])
            prev_text = text
        with open(EVENTS, encoding="utf-8") as f:
            if shas and not f.read().startswith(prev_text):
                problems.append("the record was changed, not only added to, since the last commit")
        if not shas:
            notes.append("no commit yet; run `commit` to keep the first state")
    else:
        notes.append("git not found; history is not checked")
    if not quiet:
        for n in notes:
            print("note    " + n)
        for pr in problems:
            print("PROBLEM " + pr)
        print("overall: clear" if not problems else "overall: %d problem(s)" % len(problems))
    return problems, notes


def cmd_validate(a):
    problems, _ = validate()
    sys.exit(1 if problems else 0)


def cmd_receipt(a):
    """A desk post for the Commons. Counts and checks travel; your content stays home (unless you share lessons)."""
    events = read_events()
    items = state(events)
    problems, _ = validate(quiet=True)
    days = len(set(e["at"][:10] for e in events if e.get("at")))
    open_items = [i for i in items.values() if i["status"] != "closed"]
    unsourced = [i for i in open_items if not (i.get("current") or i["line"]).get("quote")]
    out = ["Receipt from my Attention Factory (%s), %d day(s) with entries so far." % (now().strftime("%Y-%m-%d"), days),
           "Sources kept: %d. Statements: %d, %d still open. Corrections: %d, old lines kept. Closed: %d. Not yet sourced: %d. TODAYs written: %d." % (
               sum(1 for e in events if e.get("type") == "raw"), len(items), len(open_items),
               sum(1 for e in events if e.get("type") == "correction"), sum(1 for i in items.values() if i["status"] == "closed"),
               len(unsourced), sum(1 for e in events if e.get("type") == "today")),
           "Integrity check: %s." % ("everything checks out" if not problems else "%d problem(s) to fix" % len(problems))]
    if a.share_lessons:
        ls = [e for e in events if e.get("type") == "lesson"]
        if ls:
            out.append("Lessons I'm sharing:")
            out += ["- " + e["text"] for e in ls[-3:]]
        out.append("(Counts, plus the lessons above; the rest stays on my computer.)")
    else:
        out.append("(Counts only; the content of my factory stays on my computer.)")
    print("\n".join(out))


ALLOWED_LANE = {"note", "correct", "close", "lesson"}


def cmd_lane_run(a):
    """The XO applies a lane's lines through the spine and answers every one in the replies file."""
    lane = re.sub(r"[^A-Za-z0-9_-]", "", a.lane)
    path = os.path.join(LANES, lane + ".txt")
    if not os.path.isfile(path):
        raise Refused("no lane file crew/lanes/%s.txt" % lane)
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    header = [l for l in lines if l.startswith("#!")]
    body = [l for l in lines if l.strip() and not l.startswith("#!")]
    replies = []
    stamp = now().strftime("%Y-%m-%d %H:%M UTC")
    for line in body:
        if line.startswith("# ask:"):
            with open(ASKS, "a", encoding="utf-8") as f:
                f.write("- %s (from the %s lane, %s)\n" % (line[6:].strip(), lane, stamp))
            replies.append("%s | %s\n    -> for the commander: copied to ASKS.md and TODAY" % (stamp, line))
            continue
        if line.startswith("#"):
            continue
        try:
            words = shlex.split(line)
            if not words or words[0] not in ALLOWED_LANE:
                raise Refused("lanes may only note, correct, close, lesson or # ask: (ask the XO for anything else, such as adding a source)")
            ns = PARSER.parse_args(words)
            e = ns.func(ns, by=lane + "-pm")
            replies.append("%s | %s\n    -> done: %s" % (stamp, line, e.get("id")))
        except Refused as r:
            replies.append("%s | %s\n    -> refused: %s" % (stamp, line, r))
        except (ValueError, SystemExit) as err:
            replies.append("%s | %s\n    -> refused: the line could not be read (%s)" % (stamp, line, err or "bad arguments"))
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(header) + "\n")
    if replies:
        with open(os.path.join(LANES, lane + ".replies.txt"), "a", encoding="utf-8") as f:
            for r in replies:
                f.write(r + "\n")
    refused = sum(1 for r in replies if "-> refused" in r)
    print("Lane %s: %d line(s) answered, %d refused. Replies in crew/lanes/%s.replies.txt" % (lane, len(replies), refused, lane))


def cmd_commit(a):
    guard()
    if not git_available():
        raise Refused("git is not set up here (install git, then run init)")
    git("add", "-A")
    r = git("commit", "-q", "-m", a.message)
    if r.returncode != 0:
        print((r.stdout + r.stderr).strip() or "nothing to commit")
        return
    print("Committed " + git("rev-parse", "--short", "HEAD").stdout.strip() + ": " + a.message)


def cmd_show(a):
    events = read_events()
    hits = [e for e in events if a.id in (e.get("id"), e.get("target"), e.get("from"))]
    if not hits:
        raise Refused("nothing on the record for " + a.id)
    for e in hits:
        print(json.dumps(e, ensure_ascii=False, sort_keys=True))


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Refused(message)


def build_parser():
    p = Parser(prog="factory.py", description="Attention Factory starter spine (no AI inside).")
    sub = p.add_subparsers(dest="cmd", parser_class=Parser)
    s = sub.add_parser("init"); s.set_defaults(func=cmd_init)
    r = sub.add_parser("raw"); rs = r.add_subparsers(dest="rawcmd", parser_class=Parser)
    ra = rs.add_parser("add"); ra.add_argument("file"); ra.add_argument("--name"); ra.set_defaults(func=cmd_raw_add)
    n = sub.add_parser("note"); n.add_argument("text"); n.add_argument("--q", choices=["1", "2", "3"])
    n.add_argument("--source"); n.add_argument("--quote"); n.set_defaults(func=cmd_note)
    c = sub.add_parser("correct"); c.add_argument("id"); c.add_argument("text"); c.add_argument("--why", required=True)
    c.add_argument("--source"); c.add_argument("--quote"); c.set_defaults(func=cmd_correct)
    x = sub.add_parser("close"); x.add_argument("id"); x.add_argument("--why", required=True); x.set_defaults(func=cmd_close)
    l = sub.add_parser("lesson"); l.add_argument("text"); l.add_argument("--from", dest="from_"); l.set_defaults(func=cmd_lesson)
    t = sub.add_parser("today"); t.set_defaults(func=cmd_today)
    v = sub.add_parser("validate"); v.set_defaults(func=cmd_validate)
    rc = sub.add_parser("receipt"); rc.add_argument("--share-lessons", action="store_true"); rc.set_defaults(func=cmd_receipt)
    ln = sub.add_parser("lane"); ls = ln.add_subparsers(dest="lanecmd", parser_class=Parser)
    lr = ls.add_parser("run"); lr.add_argument("lane"); lr.set_defaults(func=cmd_lane_run)
    cm = sub.add_parser("commit"); cm.add_argument("message"); cm.set_defaults(func=cmd_commit)
    sh = sub.add_parser("show"); sh.add_argument("id"); sh.set_defaults(func=cmd_show)
    return p


PARSER = build_parser()

if __name__ == "__main__":
    try:
        args = PARSER.parse_args()
        if not getattr(args, "func", None):
            PARSER.print_help()
            sys.exit(0)
        args.func(args)
    except Refused as r:
        print("refused: %s" % r, file=sys.stderr)
        sys.exit(1)
