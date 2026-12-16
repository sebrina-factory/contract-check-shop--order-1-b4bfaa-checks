from app.rules import HELPERS


def _f():
    assert 'calculate_refund_amount' in HELPERS, 'helper calculate_refund_amount is not registered'
    return HELPERS['calculate_refund_amount']['fn']


def test_calculate_refund_amount_example_0():
    assert _f()(**{'requested_cents': 1500, 'order_total_cents': 5000}) == 1500

def test_calculate_refund_amount_example_1():
    assert _f()(**{'requested_cents': 6000, 'order_total_cents': 5000}) == 5000

def test_calculate_refund_amount_example_2():
    assert _f()(**{'requested_cents': 0, 'order_total_cents': 2500}) == 0


# --- examiner's edge cases ---
def test_requested_zero():
    # requested amount is zero, any order total should return 0
    assert _f()(requested_cents=0, order_total_cents=2500) == 0
    assert _f()(requested_cents=0, order_total_cents=0) == 0


def test_order_total_zero():
    # order total is zero, any requested amount should be capped at 0
    assert _f()(requested_cents=1500, order_total_cents=0) == 0
    assert _f()(requested_cents=0, order_total_cents=0) == 0


def test_requested_equals_order_total():
    # requested amount exactly matches the order total
    assert _f()(requested_cents=5000, order_total_cents=5000) == 5000


def test_requested_one_less_than_order_total():
    # requested amount is just below the order total
    assert _f()(requested_cents=4999, order_total_cents=5000) == 4999


def test_requested_one_more_than_order_total():
    # requested amount is just above the order total; should be capped
    assert _f()(requested_cents=5001, order_total_cents=5000) == 5000


def test_large_values():
    # very large numbers to ensure no overflow or truncation issues
    large_requested = 2_147_483_647  # max 32‑bit signed int
    large_total = 2_147_483_646
    assert _f()(requested_cents=large_requested, order_total_cents=large_total) == large_total
    assert _f()(requested_cents=large_total, order_total_cents=large_requested) == large_total


def test_negative_requested_and_order_total():
    # negative values are not typical but the function should still return the min
    assert _f()(requested_cents=-100, order_total_cents=500) == -100
    assert _f()(requested_cents=500, order_total_cents=-100) == -100
    assert _f()(requested_cents=-200, order_total_cents=-100) == -200
