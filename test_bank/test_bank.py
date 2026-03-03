from bank import value


def test_value():
    assert value("hello") == 0


def test_value_start():
    assert value("hi") == 20


def test_value_withoutH():
    assert value("whatsup") == 100


def test_value_caseinsenitivity():
    assert value("Hello") == 0
