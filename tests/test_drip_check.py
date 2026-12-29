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
