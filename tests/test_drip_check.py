import importlib.util
import pathlib

P = pathlib.Path(__file__).resolve().parents[1] / "skills/lifecycle-messaging-manager-agent/scripts/drip_check.py"
spec = importlib.util.spec_from_file_location("drip_check", P)
dc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc)


def r(step, day, msg="You are close. Finish the last step.", cta="finish", ch="chat", status="documents_pending"):
    return {"drip": "d1", "step": str(step), "day": str(day), "channel": ch, "status": status, "message": msg, "cta": cta}


def test_good_drip_passes():
    assert dc.check([r(1, 1), r(2, 3), r(3, 7), r(4, 14)]) == []


def test_gaps_must_widen():
    probs = dc.check([r(1, 1), r(2, 5), r(3, 6)])
    assert any("shorter" in p for p in probs)


def test_one_cta_only():
    probs = dc.check([r(1, 1, msg="Finish here https://example.com/a")])
    assert any("2 calls to action" in p for p in probs)


def test_rejection_word_on_dropoff_and_overpromise():
    probs = dc.check([r(1, 1, msg="Your application failed. You will never hear from us again.")])
    assert any("rejection" in p for p in probs) and any("promises" in p for p in probs)


def test_chat_length():
    probs = dc.check([r(1, 1, msg="word " * 100)])
    assert any("long for chat" in p for p in probs)


# --- hard inputs that used to give a false "0 problems" ----------------------------------------------------
HEAD = "drip,step,day,channel,status,message,cta\n"


def cli(data, *args):
    import contextlib, io, tempfile
    out = io.StringIO()
    with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        p = pathlib.Path(d) / "drip.csv"
        if data is not None:
            p.write_bytes(data if isinstance(data, bytes) else data.encode())
        code = dc.main([str(p), "--profile", str(p.parent / "none.md"), *args])
    return code, out.getvalue()


def test_whatsapp_and_sms_have_a_length_and_other_words_are_reported():
    for ch in ("WhatsApp", "SMS", " text ", "Chat"):
        assert any("500 characters is long" in p for p in dc.check([r(1, 1, msg="word " * 100, ch=ch)])), ch
    assert any("words is long" in p for p in dc.check([r(1, 1, msg="word " * 200, ch="E-mail")]))
    for ch in ("carrier pigeon", ""):
        assert any("is not known" in p for p in dc.check([r(1, 1, ch=ch)])), ch


def test_the_same_link_twice_is_one_call_to_action():
    link = "https://example.com/a"
    assert dc.check([r(1, 1, msg=f"Finish here: {link}.", cta=link)]) == []
    assert any("2 calls to action" in p for p in dc.check([r(1, 1, msg=f"Finish here: {link}b", cta=link)]))
    assert any("2 calls to action" in p for p in dc.check([r(1, 1, msg="See www.example.com/a")]))


def test_day_1_is_read_and_a_word_is_reported():
    assert dc.check([r("Step 1", "Day 1"), r("Step 2", "Day 3")]) == []
    probs = dc.check([r(1, "soon"), r(2, 3), dict(r(1, 1), drip="d2"), dict(r(2, 1), drip="d2")])
    assert "d1: the gaps between steps were not checked" in probs and any(p.startswith("d2: two steps") for p in probs), probs


def test_missing_cells_and_empty_messages_are_reported():
    code, out = cli(HEAD + "d1,1,1,chat\nd1,2,3,chat,pending,,Go\n")
    assert code == 1 and out.count("the message is empty") == 2, out


def test_a_phrase_that_wraps_over_a_line_is_found():
    assert any("promises" in p for p in dc.check([r(1, 1, msg="You will never hear\nfrom us again.")]))


def test_excel_files_missing_columns_and_no_rows():
    row = "d1,1,1,chat,pending,Finish the last step.,Go\n"
    for enc in ("utf-8-sig", "utf-16"):
        assert cli((HEAD + row).encode(enc))[0] == 0
    assert cli(HEAD.title() + row)[0] == 0
    for data, word in ((None, "error"), ("", "missing columns"), (HEAD, "nothing was checked"), ("drip,step,day\nd,1,1\n", "status")):
        code, out = cli(data)
        assert code == 2 and word in out and "0 problem(s)" not in out, out


def test_a_comma_without_quotes_is_reported():
    code, out = cli(HEAD + "d1,1,1,chat,pending,Hi, your application was rejected,Go\n")
    assert code == 1 and "row 1: more cells than the header" in out, out
    assert cli(HEAD + "d1,1,1,chat,pending,Finish the last step.,Go,,\n")[0] == 0


def test_steps_of_one_drip_stay_together():
    rows = [(1, 1), (2, 9), (3, 10)]
    probs = dc.check([dict(r(s, d), drip=name) for (s, d), name in zip(rows, ("Upload", "upload", " UPLOAD "))])
    assert probs == ["Upload: gap before step 3 is shorter than the one before it"], probs
    probs = dc.check([dict(r(s, d), drip=name) for (s, d), name in zip(rows, ("Upload", "", ""))])
    assert len(probs) == 2 and all("has no drip name, so its gap was not checked" in p for p in probs), probs


def test_semicolons_are_read():
    assert cli((HEAD + "d1,1,1,chat,pending,Finish the last step.,Go\n").replace(",", ";"))[0] == 0
