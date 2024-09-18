from working import convert
import pytest


def test_one():
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
def test_two():
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
def test_three():
    with pytest.raises(ValueError,match="Cannot use hyphen "):
        convert("09:00 AM - 17:00 PM")
    with pytest.raises(ValueError, match="")
