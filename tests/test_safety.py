import pytest
from main import ATM


def test_access_and_cents():
    atm = ATM(lambda value: value == "sample")
    assert not atm.check_pin("wrong")
    with pytest.raises(PermissionError):
        atm.deposit("1")
    assert atm.check_pin("sample")
    atm.deposit("0.10")
    atm.withdraw("0.01")
    assert atm.balance_cents == 100009


@pytest.mark.parametrize("amount", ["-1", "0", "1.001", "NaN", "Infinity", "1000.01"])
def test_invalid(amount):
    atm = ATM(lambda _: True)
    atm.check_pin("sample")
    with pytest.raises(ValueError):
        atm.withdraw(amount)
    assert atm.balance_cents == 100000
