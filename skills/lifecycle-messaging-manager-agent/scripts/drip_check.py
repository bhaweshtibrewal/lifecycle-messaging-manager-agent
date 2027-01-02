#!/usr/bin/env python3
"""Check a drip plan before it goes live. Standard library only.

usage: drip_check.py drip.csv [--chat-max 320] [--email-words 180]

drip.csv columns: drip, step, day, channel, status, message, cta (all needed, upper or lower case)
channel: chat (or WhatsApp), text (or SMS) or email. Any other word is reported, because its length is not checked.
`cta` holds the call to action; extra links in the message count as extra calls to action. The same link twice is one.
Checks: gaps widen within a drip, one call to action, length per channel, no rejection words on drop-off statuses,
opt-out wording that over-promises. Exit 1 when anything is found, 2 when the file could not be read or has no rows.

It does NOT see: opt-in records, quiet hours, template approval or a link written without http or www.
The rejection and opt-out checks know English words only.
"""
import argparse
import csv
import io
import re
import sys
from collections import defaultdict

LINK = re.compile(r"(?:https?://|www\.)[^\s<>\"']+", re.I)
CHANNELS = {"chat": "chat", "whatsapp": "chat", "whats app": "chat", "whatsapp business": "chat", "text": "text",
            "sms": "text", "text message": "text", "email": "email", "e-mail": "email", "mail": "email"}
COLUMNS = ("drip", "step", "day", "channel", "status", "message", "cta")
REJECT = re.compile(r"\b(rejected|refused|failed|denied|declined|disqualified)\b", re.I)
DROPOFF = re.compile(r"pending|abandon|incomplete|started|dropped|inactive", re.I)
OVERPROMISE = re.compile(r"never hear from us|never contact you|no more messages of any kind|never (message|email) you", re.I)


def read_text(path):
    """The text of a file saved as UTF-8 (with or without a mark, as Excel does) or as UTF-16 with a mark."""
    with open(path, "rb") as fh:
        raw = fh.read()
    return raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig")


def number(text):
    """3, "Day 3" and "step 3" are 3. Anything else is None."""
    m = re.fullmatch(r"(?:(?:day|step)\s*)?[+]?(\d+)(?:\.0+)?", (text or "").strip(), re.I)
    return int(m.group(1)) if m else None


def links(text):
    return {x.rstrip(".,;:!?)") for x in LINK.findall(text)}


def check(rows, chat_max=320, email_words=180):
    probs = []
    by_drip = defaultdict(list)
    rows = [{k: r.get(k) or "" for k in COLUMNS} for r in rows]
    for r in rows:
        by_drip[" ".join(r["drip"].lower().split())].append(r)
    probs += [f"step {r['step'] or '?'} has no drip name, so its gap was not checked" for r in by_drip.pop("", [])]
    for steps in by_drip.values():
        drip = steps[0]["drip"]
        bad = [f"{drip} step {s['step'] or '?'}: {k} '{s[k]}' is not a number" for s in steps for k in ("step", "day") if number(s[k]) is None]
        if bad:
            probs += bad + [f"{drip}: the gaps between steps were not checked"]
            continue
        days = [number(s["day"]) for s in sorted(steps, key=lambda s: number(s["step"]))]
        gaps = [b - a for a, b in zip(days, days[1:])]
        for i in range(1, len(gaps)):
            if gaps[i] < gaps[i - 1]:
                probs.append(f"{drip}: gap before step {i + 2} is shorter than the one before it")
        if any(g <= 0 for g in gaps):
            probs.append(f"{drip}: two steps on the same day or out of order")
    for r in rows:
        tag = f"{r['drip']} step {r['step']}"
        msg, ch = r["message"], " ".join(r["channel"].lower().split())
        kind, flat = CHANNELS.get(ch), " ".join(msg.split())
        if not flat:
            probs.append(f"{tag}: the message is empty")
        if kind is None:
            probs.append(f"{tag}: channel '{ch}' is not known, so the length was not checked")
        ctas = len(links(msg) | links(r["cta"])) + (1 if r["cta"].strip() and not links(r["cta"]) else 0)
        if ctas != 1:
            probs.append(f"{tag}: {ctas} calls to action, use exactly one")
        if kind in ("chat", "text") and len(msg) > chat_max:
            probs.append(f"{tag}: {len(msg)} characters is long for {ch}")
        if kind == "email" and len(msg.split()) > email_words:
            probs.append(f"{tag}: {len(msg.split())} words is long for a reminder email")
        if DROPOFF.search(r["status"]) and REJECT.search(flat):
            probs.append(f"{tag}: rejection word on a drop-off status")
        if OVERPROMISE.search(flat):
            probs.append(f"{tag}: opt-out wording promises more than the system can keep")
    return probs


# Self-setup: project facts from .crew/ (a flag you type wins, then the saved key, then the built-in default).
CREW_SLUG = "lifecycle-messaging-manager-agent"
CREW_KEYS = {'chat_max': ('--chat-max', None), 'email_words': ('--email-words', None)}


def _read_crew_keys(path):
    """Read `key: value` lines above the first `## ` heading of a .crew/ file. Missing file: no keys."""
    import re as _re
    keys = {}
    try:
        text = read_text(path)
    except FileNotFoundError:
        return keys
    except (OSError, UnicodeDecodeError) as e:
        print(f"note: {path} could not be read, so its answers are not used ({e})", file=sys.stderr)
        return keys
    for line in text.splitlines():
        if line.startswith("## "):
            break
        m = _re.match(r"^\s*(?:[-*]\s+)?([A-Za-z0-9_]+):\s*(.+?)\s*$", line)
        if m:
            keys[m.group(1).lower()] = m.group(2)
    return keys


def _with_crew_profile(argv):
    """Take out --profile PATH (default .crew/profile.md) and fill flags the user did not type from the saved keys."""
    import os as _os
    path, rest, i = _os.path.join(".crew", "profile.md"), [], 0
    while i < len(argv):
        a = argv[i]
        if a == "--profile" and i + 1 < len(argv):
            path, i = argv[i + 1], i + 2
            continue
        if a.startswith("--profile="):
            path, i = a.split("=", 1)[1], i + 1
            continue
        rest.append(a)
        i += 1
    keys = _read_crew_keys(path)
    keys.update(_read_crew_keys(_os.path.join(_os.path.dirname(path) or ".", CREW_SLUG + ".md")))
    for key, (flag, sub) in CREW_KEYS.items():
        subs = (sub,) if isinstance(sub, str) else tuple(sub or ())
        if key not in keys or (subs and not any(x in rest for x in subs)) or "-h" in rest or "--help" in rest:
            continue
        if any(len(x) > 2 and flag.startswith(x.split("=")[0]) for x in rest):
            continue
        rest += [flag, keys[key]]
    return rest


def main(argv):
    argv = _with_crew_profile(sys.argv[1:] if argv is None else list(argv))
    if not argv:
        print(__doc__)
        return 2
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv")
    p.add_argument("--chat-max", type=int, default=320)
    p.add_argument("--email-words", type=int, default=180)
    a = p.parse_args(argv)
    try:
        text = read_text(a.csv)
        first = (text.splitlines() or [""])[0]
        reader = csv.reader(io.StringIO(text, newline=""), delimiter=max(",;\t", key=first.count))
        header = [h.strip().lower() for h in next(reader, [])]
        missing = [c for c in COLUMNS if c not in header]
        if missing:
            raise ValueError(f"missing columns: {', '.join(missing)}")
        cells = [r for r in reader if any(c.strip() for c in r)]
        rows = [dict(zip(header, r)) for r in cells]
        if not rows:
            raise ValueError("no messages in the file, so nothing was checked")
    except (OSError, ValueError, csv.Error) as e:
        print(f"error: {a.csv}: {e}", file=sys.stderr)
        return 2
    probs = [f"row {n}: more cells than the header: a comma without quotes moves every later cell, so it was not checked right"
             for n, r in enumerate(cells, 1) if any(c.strip() for c in r[len(header):])] + check(rows, a.chat_max, a.email_words)
    for p in probs:
        print(p)
    print(f"drip_check: {len(rows)} message(s), {len(probs)} problem(s)")
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
