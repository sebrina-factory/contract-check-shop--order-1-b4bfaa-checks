from app.rules import HELPERS


def _f():
    assert 'generate_idempotency_key' in HELPERS, 'helper generate_idempotency_key is not registered'
    return HELPERS['generate_idempotency_key']['fn']


def test_generate_idempotency_key_example_0():
    assert _f()(**{'ticket_id': 'T1', 'order_id': 'O1'}) == 'idemp-T1-O1'

def test_generate_idempotency_key_example_1():
    assert _f()(**{'ticket_id': 'T99', 'order_id': 'O55'}) == 'idemp-T99-O55'

def test_generate_idempotency_key_example_2():
    assert _f()(**{'ticket_id': 'ABC', 'order_id': 'XYZ'}) == 'idemp-ABC-XYZ'


# --- examiner's edge cases ---
def test_example_one():
    assert _f()(ticket_id="T1", order_id="O1") == "idemp-T1-O1"


def test_example_two():
    assert _f()(ticket_id="T99", order_id="O55") == "idemp-T99-O55"


def test_example_three():
    assert _f()(ticket_id="ABC", order_id="XYZ") == "idemp-ABC-XYZ"


def test_empty_strings():
    # zero‑length inputs
    assert _f()(ticket_id="", order_id="") == "idemp--"


def test_whitespace_strings():
    # strings that contain only whitespace characters
    assert _f()(ticket_id=" ", order_id="\t") == "idemp- -\t"


def test_long_strings():
    # very long identifiers (boundary of typical length limits)
    long_ticket = "T" * 1000
    long_order = "O" * 1000
    expected = f"idemp-{long_ticket}-{long_order}"
    assert _f()(ticket_id=long_ticket, order_id=long_order) == expected


def test_non_string_ticket_id():
    # ticket_id is not a string – should raise a TypeError
    try:
        _f()(ticket_id=123, order_id="O1")
    except Exception as e:
        assert isinstance(e, TypeError)


def test_non_string_order_id():
    # order_id is not a string – should raise a TypeError
    try:
        _f()(ticket_id="T1", order_id=456)
    except Exception as e:
        assert isinstance(e, TypeError)


def test_none_ticket_id():
    # ticket_id is None – should raise a TypeError
    try:
        _f()(ticket_id=None, order_id="O1")
    except Exception as e:
        assert isinstance(e, TypeError)


def test_none_order_id():
    # order_id is None – should raise a TypeError
    try:
        _f()(ticket_id="T1", order_id=None)
    except Exception as e:
        assert isinstance(e, TypeError)
