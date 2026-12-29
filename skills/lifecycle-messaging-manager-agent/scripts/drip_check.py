#!/usr/bin/env python3
"""Check a drip plan before it goes live. Standard library only.

usage: drip_check.py drip.csv [--chat-max 320] [--email-words 180]

drip.csv columns: drip, step, day, channel (chat|text|email), status, message, cta
`cta` holds the call to action; extra links in the message count as extra calls to action.
Checks: gaps widen within a drip, one call to action, length per channel, no rejection words on drop-off statuses,
opt-out wording that over-promises. Exit 1 when anything is found.
"""
import csv
import re
import sys
from collections import defaultdict

LINK = re.compile(r"https?://\S+")
REJECT = re.compile(r"\b(rejected|refused|failed|denied|declined|disqualified)\b", re.I)
DROPOFF = re.compile(r"pending|abandon|incomplete|started|dropped|inactive", re.I)
OVERPROMISE = re.compile(r"never hear from us|never contact you|no more messages of any kind|never (message|email) you", re.I)


def check(rows, chat_max=320, email_words=180):
    probs = []
    by_drip = defaultdict(list)
    for r in rows:
        by_drip[r["drip"]].append(r)
    for drip, steps in by_drip.items():
        days = [int(s["day"]) for s in sorted(steps, key=lambda s: int(s["step"]))]
        gaps = [b - a for a, b in zip(days, days[1:])]
        for i in range(1, len(gaps)):
            if gaps[i] < gaps[i - 1]:
                probs.append(f"{drip}: gap before step {i + 2} is shorter than the one before it")
        if any(g <= 0 for g in gaps):
            probs.append(f"{drip}: two steps on the same day or out of order")
    for r in rows:
        tag = f"{r['drip']} step {r['step']}"
        msg, ch = r.get("message", ""), r.get("channel", "").strip().lower()
        ctas = (1 if (r.get("cta") or "").strip() else 0) + len(LINK.findall(msg))
        if ctas != 1:
            probs.append(f"{tag}: {ctas} calls to action, use exactly one")
        if ch in ("chat", "text") and len(msg) > chat_max:
            probs.append(f"{tag}: {len(msg)} characters is long for {ch}")
        if ch == "email" and len(msg.split()) > email_words:
            probs.append(f"{tag}: {len(msg.split())} words is long for a reminder email")
        if DROPOFF.search(r.get("status", "")) and REJECT.search(msg):
            probs.append(f"{tag}: rejection word on a drop-off status")
        if OVERPROMISE.search(msg):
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
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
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
        if any(x == flag or x.startswith(flag + "=") for x in rest):
            continue
        rest += [flag, keys[key]]
    return rest


def main(argv):
    argv = _with_crew_profile(sys.argv[1:] if argv is None else list(argv))
    if not argv:
        print(__doc__)
        return 2
    chat_max = int(argv[argv.index("--chat-max") + 1]) if "--chat-max" in argv else 320
    email_words = int(argv[argv.index("--email-words") + 1]) if "--email-words" in argv else 180
    with open(argv[0], newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    probs = check(rows, chat_max, email_words)
    for p in probs:
        print(p)
    print(f"drip_check: {len(rows)} message(s), {len(probs)} problem(s)")
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
