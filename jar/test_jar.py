import pytest
from jar import Jar


def test_init():
    assert Jar().capacity == 12
    assert Jar(5).capacity == 5

    with pytest.raises(ValueError):
        Jar(-1)


def test_str():
    jar = Jar(3)
    assert str(jar) == ""

    jar.deposit(2)
    assert str(jar) == "🍪🍪"


def test_deposit():
    jar = Jar(3)
    jar.deposit(2)
    assert jar.size == 2

    with pytest.raises(ValueError):
        jar.deposit(2)


def test_withdraw():
    jar = Jar(3)
    jar.deposit(3)
    jar.withdraw(2)
    assert jar.size == 1

    with pytest.raises(ValueError):
        jar.withdraw(2)
