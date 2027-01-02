#!/usr/bin/env python3
"""Who gets which follow-up today, with the finished message. For a list of people in a spreadsheet and no sending tool.

    python3 today.py people.csv                              today, ids and counts only
    python3 today.py people.csv --date 2027-01-14 --save send-0114.csv     the finished messages in a new file

people.csv, one row per person and case (order of the columns does not matter):
  id          any short code
  case        stopped, quote, payment, trial, once or cart (references/cadences.csv, or your own file with --cadences)
  since       the day it began: stopped, sent the quote, payment failed, 3 days before the trial ends, bought, left the basket
  last_step   0 or empty: nothing sent yet
  last_sent   the day of that message, needed from step 1 on
  replied, done, stop          yes or no. stop: this person wants no more messages
  ok_email, ok_chat            yes only with their consent for that channel
  name, thing, left, link, amount, date     what goes into the text. Only what the message uses is needed

It never sends. Nobody who replied, finished or said stop is written to. Nobody without consent either. A word it does not know in those
columns counts as "do not write" and is reported. A row with more or fewer cells than the header is not judged, because every cell may be
in the wrong column. One message a day per id, also when last_sent says that one went out today.
It does not see: replies in your inbox, the time of day where they live or whether WhatsApp approved your template.
Exit 0: every row was judged. Exit 1: some rows need a look. Exit 2: nothing was read.
"""
import argparse
import csv
import datetime
import io
import os
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent.parent / "references" / "cadences.csv"
YES, NO = {"yes", "y", "true", "1", "x", "ja", "si", "sí", "oui", "sim"}, {"no", "n", "false", "0", "-", "nein", "non", "não", "nao"}
NEEDED = ("id", "case", "since", "replied", "done", "stop", "ok_email", "ok_chat")
BROKEN = "(broken)"
TOO_OLD = 45  # days late with the first message: our rule of thumb


def die(text):
    print("today: " + text, file=sys.stderr)
    raise SystemExit(2)


def line(text):
    """One line without hidden characters, so a cell cannot add a line to a message or to this report."""
    return "".join(c for c in " ".join(text.split()) if c.isprintable())


def safe_cell(text):
    """A spreadsheet runs a cell that begins like a formula. A plain number or phone number stays as it is."""
    return "'" + text if re.match(r"\s*[=+@-]", text) and not re.fullmatch(r"[+-]?[\d\s().,-]+", text) else text


def column(text):
    """A column name as it is looked up: "First name" and "first_name" are the same."""
    return (text or "").strip().lower().replace(" ", "_")


def read_rows(path):
    try:
        raw = pathlib.Path(path).read_bytes()
        text = raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig")
    except (OSError, UnicodeDecodeError) as err:
        die(f"{path} could not be read: {type(err).__name__}")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    first = text.split("\n", 1)[0]
    mark = max(",;\t", key=first.count)
    try:
        rows = list(csv.DictReader(io.StringIO(text), delimiter=mark))
    except csv.Error as err:
        die(f"{path} could not be read: {err}")
    out = []
    for r in rows:
        row = {column(k): (v or "").strip() for k, v in r.items() if not isinstance(v, list)}
        cut = [k for k, v in r.items() if k and v is None and column(k) in NEEDED]
        row[BROKEN] = "more cells than the header: a comma without quotes moves every later cell" if None in r else f"the row ends before {cut[0]}" if cut else ""
        out.append(row)
    return out


def day(text):
    for shape in ("%Y-%m-%d", "%d.%m.%Y"):
        try:
            return datetime.datetime.strptime(text, shape).date()
        except ValueError:
            pass
    return None


def flag(text):
    """True, False or None for a word that is not known. Empty is no."""
    t = text.lower()
    return True if t in YES else False if t in NO or not t else None


def judge(row, plan, now):
    """(kind, note, step or None). kind: send, wait, over, held or look."""
    look = lambda why: ("look", why, None)  # noqa: E731
    if row.get(BROKEN):
        return look(row[BROKEN])
    marks = {k: flag(row.get(k, "")) for k in ("replied", "done", "stop", "ok_email", "ok_chat")}
    for k in ("stop", "done", "replied"):
        if marks[k]:
            return "over", {"stop": "said stop", "done": "finished", "replied": "answered: write back yourself"}[k], None
    odd = [k for k, v in marks.items() if v is None]
    if odd:
        return look(f"'{row[odd[0]]}' in {odd[0]} is neither yes nor no: nothing is written")
    steps = plan.get(row["case"].lower())
    if not steps:
        return look(f"no case called '{row['case']}'")
    since = day(row["since"])
    if not since:
        return look(f"since '{row['since']}' is not a date like 2027-01-31")
    last = row.get("last_step", "") or "0"
    if not re.fullmatch(r"\d+", last):
        return look(f"last_step '{last}' is not a number")
    last = int(last)
    if last >= len(steps):
        return "over", "had every message of this case", None
    step = steps[last]
    due = since + datetime.timedelta(days=int(step["day"]))
    if last:
        sent = day(row.get("last_sent", ""))
        if not sent or sent > now:
            return look("last_sent is missing, not readable or in the future")
        due = max(due, sent + datetime.timedelta(days=int(step["day"]) - int(steps[last - 1]["day"])))
    elif (now - due).days > TOO_OLD:
        return look(f"{(now - due).days} days late for a first message: write one line yourself or let it be")
    if now < due:
        return "wait", f"step {last + 1} on {due}", None
    way = step["channel"]
    if not marks["ok_" + way]:
        if way == "chat" and marks["ok_email"]:
            way = "email"
        else:
            return "held", f"no consent for {way}", None
    text = step["message"]
    names = [column(p) for p in re.findall(r"\{([^{}]*)\}", text)]
    if re.search(r"[{}]", re.sub(r"\{[^{}]*\}", "", text)) or "" in names:
        return look("the message of this step has a { or } that belongs to no placeholder")
    empty = [p for p in dict.fromkeys(names) if p == BROKEN or not row.get(p)]
    if empty:
        return look("the message needs " + ", ".join(empty) + " and the row has none")
    text = re.sub(r"\{([^{}]*)\}", lambda m: row[column(m.group(1))], text)
    if way == "email" and not text.startswith("Subject:"):
        text = f"Subject: {row.get('thing') or 'A short question'}\n\n{text}"
    return "send", f"step {last + 1} by {way}", {"step": last + 1, "channel": way, "category": step.get("category", ""), "message": text}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("people")
    ap.add_argument("--date")
    ap.add_argument("--cadences", default=str(HERE))
    ap.add_argument("--save")
    args = ap.parse_args(argv)
    now = day(args.date) if args.date else datetime.date.today()
    if not now:
        die("--date must look like 2027-01-31")
    if args.save and os.path.exists(args.save):
        die(f"{args.save} exists already. Nothing is overwritten")
    plan = {}
    for r in read_rows(args.cadences):
        if r[BROKEN]:
            die(f"{args.cadences}: {r[BROKEN]}")
        if not r.get("drip") or not r.get("message") or not re.fullmatch(r"\d+", r.get("day", "")) or r.get("channel") not in ("email", "chat"):
            die(f"{args.cadences}: a step has no drip, no message, no day as a number or a channel that is not email or chat")
        plan.setdefault(r["drip"].lower(), []).append(r)
    for steps in plan.values():
        if all(re.fullmatch(r"\d+", s.get("step", "")) for s in steps):
            steps.sort(key=lambda s: int(s["step"]))
    rows = [{k: line(v) for k, v in r.items()} for r in read_rows(args.people) if any(v for k, v in r.items() if k != BROKEN)]
    if not rows:
        die(f"{args.people} has no rows")
    missing = [c for c in NEEDED if c not in rows[0]]
    if missing:
        die(f"{args.people} has no column " + ", ".join(missing) + ". Without it nobody can tell who must not be written to")
    who = lambda r: r["id"].casefold()  # noqa: E731
    stopped = {who(r) for r in rows if flag(r["stop"]) is not False or r[BROKEN]}
    judged = []
    for r in rows:
        kind, note, out = judge(r, plan, now)
        if kind in ("send", "wait", "held") and who(r) in stopped:
            kind, note, out = "over", "said stop in another row" + (", or that row is broken" if any(x[BROKEN] and who(x) == who(r) for x in rows) else ""), None
        judged.append([r, kind, note, out])
    sends = sorted((j for j in judged if j[1] == "send"), key=lambda j: j[3]["category"] != "service")
    taken = {who(r) for r in rows if day(r.get("last_sent", "")) == now}
    for j in sends:
        if who(j[0]) in taken:
            j[1], j[2], j[3] = "wait", "has another message today", None
        taken.add(who(j[0]))
    for kind, title in (("send", "SEND TODAY"), ("look", "NEEDS A LOOK"), ("held", "NO CONSENT"), ("wait", "LATER"), ("over", "DO NOT WRITE")):
        part = [j for j in judged if j[1] == kind]
        print(f"{title}: {len(part)}")
        for r, _, note, _ in part:
            print(f"  {r['id'] or '(no id)'}  {r['case']}: {note}")
    ready = [j for j in judged if j[1] == "send"]
    if args.save and ready:
        try:
            handle = open(args.save, "x", encoding="utf-8", newline="")
        except OSError as err:
            die(f"{args.save} could not be written: {err.strerror}")
        with handle:
            out = csv.writer(handle)
            out.writerow(["id", "case", "step", "channel", "category", "message"])
            out.writerows([safe_cell(j[0]["id"]), j[0]["case"], j[3]["step"], j[3]["channel"], j[3]["category"], safe_cell(j[3]["message"])] for j in ready)
        print(f"{len(ready)} finished messages in {args.save}. After sending, write the step and the day into last_step and last_sent.")
    print(f"{len(rows)} rows judged for {now}. Read your inbox first: a reply that is not in the list cannot be seen here.")
    return 1 if any(j[1] == "look" for j in judged) else 0


if __name__ == "__main__":
    sys.exit(main())
