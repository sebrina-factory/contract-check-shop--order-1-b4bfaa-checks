from app.rules import HELPERS


def _f():
    assert 'check_missing_info' in HELPERS, 'helper check_missing_info is not registered'
    return HELPERS['check_missing_info']['fn']


def test_check_missing_info_example_0():
    assert _f()(**{'ticket_text': 'I want a refund for my order.'}) == False

def test_check_missing_info_example_1():
    assert _f()(**{'ticket_text': 'Please help.'}) == True

def test_check_missing_info_example_2():
    assert _f()(**{'ticket_text': ''}) == True


# --- examiner's edge cases ---
def test_empty_string_is_missing():
    result = _f()(ticket_text="")
    assert result is True


def test_whitespace_only_is_missing():
    result = _f()(ticket_text="   \t\n  ")
    assert result is True


def test_single_character_is_missing():
    result = _f()(ticket_text="a")
    assert result is True


def test_refund_with_order_is_not_missing():
    result = _f()(ticket_text="I want a refund for my order.")
    assert result is False


def test_refund_without_order_is_missing():
    result = _f()(ticket_text="I want a refund.")
    assert result is True


def test_leading_and_trailing_whitespace_preserves_detection():
    result = _f()(ticket_text="   I want a refund for my order.   ")
    assert result is False


def test_very_long_text_containing_needed_info_is_not_missing():
    long_text = ("Please process my refund for order #12345. " * 100).strip()
    result = _f()(ticket_text=long_text)
    assert result is False


def test_non_string_input_raises_type_error():
    try:
        _f()(ticket_text=123)
    except Exception as exc:
        assert isinstance(exc, TypeError)
    else:
        assert False, "TypeError was not raised for non‑string input"
