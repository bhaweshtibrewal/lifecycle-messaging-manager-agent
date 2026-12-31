"""today.py: who must never be written to, the days and hard inputs."""
import contextlib
import csv
import importlib.util
import io
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills/lifecycle-messaging-manager-agent"


def load(name):
    spec = importlib.util.spec_from_file_location(name, SKILL / "scripts" / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


td, dc = load("today"), load("drip_check")
HEAD = "id,case,since,last_step,last_sent,replied,done,stop,ok_email,ok_chat,name,thing,left,link,amount,date\n"
TAIL = ",Ada,the course,one lesson,https://a.example/x,\"1,234.50 EUR\",31 May\n"


def run(body, *args, code="utf-8", head=HEAD):
    out = io.StringIO()
    with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        p, s = pathlib.Path(d, "p.csv"), pathlib.Path(d, "s.csv")
        p.write_bytes((head + body).encode(code))
        try:
            rc = td.main([str(p), "--date", "2027-01-14", "--save", str(s), *args])
        except SystemExit as stop:
            rc = stop.code
        sent = list(csv.DictReader(s.open(encoding="utf-8"))) if s.exists() else []
    return rc, out.getvalue(), sent


def test_nobody_who_said_stop_answered_or_finished():
    for marks in ("no,no,yes", "no,no,YES", "no,no,x", "no,no,Ja", "yes,no,no", "no,TRUE,no", "no,no,please not", "maybe,no,no"):
        assert run("a,stopped,2027-01-13,0,," + marks + ",yes,yes" + TAIL)[2] == [], marks


def test_stop_in_another_row_counts_for_the_person():
    rows = "a,stopped,2027-01-13,0,,no,no,no,yes,yes" + TAIL + "a,cart,2026-01-01,2,2026-01-05,no,no,yes,yes,yes" + TAIL
    rc, text, sent = run(rows)
    assert sent == [] and "said stop in another row" in text


def test_consent_per_channel_and_fallback():
    assert run("a,stopped,2027-01-13,0,,no,no,no,no,no" + TAIL)[2] == []
    assert run("a,stopped,2027-01-13,0,,no,no,no,,," + TAIL[1:])[2] == []
    sent = run("a,stopped,2027-01-13,0,,no,no,no,yes,no" + TAIL)[2]
    assert sent[0]["channel"] == "email" and sent[0]["message"].startswith("Subject: the course")


def test_days_and_a_late_step_moves_the_next():
    assert "step 1 on 2027-01-15" in run("a,stopped,2027-01-14,0,,no,no,no,yes,yes" + TAIL)[1]
    assert "step 2 on 2027-01-15" in run("a,stopped,2027-01-01,1,13.01.2027,no,no,no,yes,yes" + TAIL)[1]
    assert run("a,stopped,2027-01-01,1,2027-01-12,no,no,no,yes,yes" + TAIL)[2][0]["step"] == "2"
    assert "had every message" in run("a,cart,2027-01-01,2,2027-01-05,no,no,no,yes,yes" + TAIL)[1]


def test_one_message_a_day_and_service_first():
    rows = "a,stopped,2027-01-13,0,,no,no,no,yes,yes" + TAIL + "a,payment,2027-01-14,0,,no,no,no,yes,yes" + TAIL
    sent = run(rows)[2]
    assert [s["case"] for s in sent] == ["payment"] and "1,234.50 EUR" in sent[0]["message"]


def test_rows_that_cannot_be_judged_are_named():
    for row, words in (("a,stopped,13/01/27,0,,no,no,no,yes,yes" + TAIL, "is not a date"), ("a,other,2027-01-13,0,,no,no,no,yes,yes" + TAIL, "no case called"),
                       ("a,stopped,2027-01-01,1,,no,no,no,yes,yes" + TAIL, "last_sent is missing"), ("a,stopped,2027-01-01,one,,no,no,no,yes,yes" + TAIL, "not a number"),
                       ("a,stopped,2027-01-13,0,,no,no,no,yes,yes,,x,y,z,1,2\n", "needs name"), ("a,stopped,2026-10-01,0,,no,no,no,yes,yes" + TAIL, "days late")):
        rc, text, sent = run(row)
        assert rc == 1 and words in text and sent == [], (words, text)


def test_missing_column_and_empty_file_stop():
    rc, text, _ = run("a,stopped,2027-01-13\n", head="id,case,since\n")
    assert rc == 2 and "stop" in text
    assert run("")[0] == 2 and run("", head="")[0] == 2


def test_excel_files():
    row = "a,stopped,2027-01-13,0,,no,no,no,yes,yes" + TAIL.replace('"1,234.50 EUR"', "5 EUR")
    assert len(run(row, code="utf-8-sig")[2]) == 1 and len(run(row, code="utf-16")[2]) == 1
    assert len(run(row.replace(",", ";"), head=HEAD.replace(",", ";"))[2]) == 1


def test_our_own_cadences_pass_our_own_check():
    rows = list(csv.DictReader(io.StringIO(dc.read_text(SKILL / "references/cadences.csv"))))
    assert len(rows) == 17 and dc.check(rows) == []
    assert all(len(r["message"]) <= 320 for r in rows if r["channel"] == "chat")
