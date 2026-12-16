from app.rules import HELPERS


def _f():
    assert 'format_reply_message' in HELPERS, 'helper format_reply_message is not registered'
    return HELPERS['format_reply_message']['fn']


def test_format_reply_message_example_0():
    assert _f()(**{'refund_cents': 1500}) == 'Your refund of $15.00 has been processed.\n\nSupport'

def test_format_reply_message_example_1():
    assert _f()(**{'refund_cents': 0}) == 'No refund was applied.\n\nSupport'

def test_format_reply_message_example_2():
    assert _f()(**{'refund_cents': 1250}) == 'Your refund of $12.50 has been processed.\n\nSupport'


# --- examiner's edge cases ---
def test_refund_zero():
    assert _f()(refund_cents=0) == "No refund was applied.\n\nSupport"


def test_refund_one_cent():
    assert _f()(refund_cents=1) == "Your refund of $0.01 has been processed.\n\nSupport"


def test_refund_one_dollar():
    assert _f()(refund_cents=100) == "Your refund of $1.00 has been processed.\n\nSupport"


def test_refund_typical():
    assert _f()(refund_cents=1250) == "Your refund of $12.50 has been processed.\n\nSupport"


def test_refund_large_amount():
    assert _f()(refund_cents=123456) == "Your refund of $1234.56 has been processed.\n\nSupport"


def test_refund_negative_raises():
    try:
        _f()(refund_cents=-5)
    except Exception as exc:
        assert isinstance(exc, ValueError)
    else:
        assert False, "Expected ValueError for negative refund_cents"
