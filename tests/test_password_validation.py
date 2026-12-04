
import pytest

def validate_password_length(password):
    """Validate an application's minimum password length."""
    return len(password) >= 12

@pytest.mark.parametrize(
    "password, expected",
    [
        ("", False),
        ("abc", False),
        ("abcdefghijk", False),
        ("abcdefghijkl", True),
        ("abcdefghijklm", True),
        ("SecurePassword123!", True),
    ],
)
def test_password_length(password, expected):
    assert validate_password_length(password) == expected