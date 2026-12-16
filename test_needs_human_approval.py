from app.rules import HELPERS


def _f():
    assert 'needs_human_approval' in HELPERS, 'helper needs_human_approval is not registered'
    return HELPERS['needs_human_approval']['fn']


def test_needs_human_approval_example_0():
    assert _f()(**{'refund_cents': 24999}) == False

def test_needs_human_approval_example_1():
    assert _f()(**{'refund_cents': 25000}) == True

def test_needs_human_approval_example_2():
    assert _f()(**{'refund_cents': 30000}) == True


# --- examiner's edge cases ---
def test_refund_zero():
    assert _f()(refund_cents=0) is False


def test_refund_negative():
    # Assuming negative amounts are not flagged for human review
    assert _f()(refund_cents=-1) is False


def test_refund_just_below_limit():
    assert _f()(refund_cents=24_999) is False


def test_refund_at_limit():
    assert _f()(refund_cents=25_000) is True


def test_refund_just_above_limit():
    assert _f()(refund_cents=25_001) is True


def test_refund_large_amount():
    assert _f()(refund_cents=1_000_000) is True
