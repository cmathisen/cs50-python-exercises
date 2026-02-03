import pytest
from jar import Jar

def test_init():
    jar = Jar()
    assert jar.capacity == 12
    assert jar.size == 0
    jar = Jar(299)
    assert jar.capacity == 299
    assert jar.size == 0

def test_capacity():
    jar = Jar()
    assert jar.capacity == 12
    jar.capacity = 140
    assert jar.capacity == 140
    with pytest.raises(ValueError):
        jar.capacity = 'hello'
        jar.capacity = -121

def test_size():
    jar = Jar()
    assert jar.size == 0
    jar.size = 10
    assert jar.size == 10
    with pytest.raises(ValueError):
        jar.size = 'hello'
        jar.size = -12222

def test_deposit():
    jar = Jar()
    assert jar.size == 0
    jar.deposit(10)
    assert jar.size == 10
    with pytest.raises(ValueError):
        jar.deposit(3)
        jar.deposit(-399)
        jar.deposit('hello')

def test_withdraw():
    jar = Jar()
    assert jar.size == 0
    jar.deposit(10)
    assert jar.size == 10
    with pytest.raises(ValueError):
        jar.withdraw('hello')
        jar.withdraw(40000)
    jar.withdraw(8)
    assert jar.size == 2
    with pytest.raises(ValueError):
        jar.withdraw(3)
    jar.withdraw(2)
    assert jar.size == 0

def test_str():
    jar = Jar()
    assert jar.size == 0
    assert str(jar) == ''
    jar.deposit(5)
    assert str(jar) == '🍪🍪🍪🍪🍪'
    jar.withdraw(3)
    assert str(jar) == '🍪🍪'
