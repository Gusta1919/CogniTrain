import pytest
from auth import is_password_valid

@pytest.mark.parametrize("password", ["StrongP@ssw0rd123"])
def test_valid_password(password: str) -> None:
    '''Test that a valid password is accepted.'''
    assert is_password_valid("StrongP@ssw0rd123") == True
    assert is_password_valid(password) == True

@pytest.mark.parametrize("password", ["short"])
def test_short_password(password: str) -> None:
    '''Test that a short password is rejected.'''
    assert is_password_valid("short") == False
    assert is_password_valid(password) == False

@pytest.mark.parametrize("password", ["password", "123456"])
def test_weak_password(password: str) -> None:
    '''Test that a weak password is rejected.'''
    assert is_password_valid("password") == False
    assert is_password_valid(password) == False