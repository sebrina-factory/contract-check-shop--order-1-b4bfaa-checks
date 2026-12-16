from app.rules import HELPERS


def _f():
    assert 'validate_ticket_payload' in HELPERS, 'helper validate_ticket_payload is not registered'
    return HELPERS['validate_ticket_payload']['fn']


def test_validate_ticket_payload_example_0():
    assert _f()(**{'ticket_id': 'T123', 'order_id': 'O456'}) == True

def test_validate_ticket_payload_example_1():
    assert _f()(**{'ticket_id': '', 'order_id': 'O456'}) == False

def test_validate_ticket_payload_example_2():
    assert _f()(**{'ticket_id': 'T123', 'order_id': ''}) == False


# --- examiner's edge cases ---
def test_both_identifiers_present():
    assert _f()(ticket_id="T123", order_id="O456") is True


def test_ticket_id_empty():
    assert _f()(ticket_id="", order_id="O456") is False


def test_order_id_empty():
    assert _f()(ticket_id="T123", order_id="") is False


def test_both_identifiers_empty():
    assert _f()(ticket_id="", order_id="") is False


def test_ticket_id_whitespace_only():
    # whitespace is not an empty string, so it should be considered present
    assert _f()(ticket_id="   ", order_id="O456") is True


def test_order_id_whitespace_only():
    # whitespace is not an empty string, so it should be considered present
    assert _f()(ticket_id="T123", order_id="   ") is True


def test_both_identifiers_whitespace_only():
    # both are non‑empty strings (whitespace), should return True
    assert _f()(ticket_id="   ", order_id="   ") is True
