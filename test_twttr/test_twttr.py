from twttr import shorten


def test_shorten():
    assert shorten("twitter") == "twttr"


def test_shorten_upper():
    assert shorten("HELLO WORLD") == "HLL WRLD"


def test_shorten_novowels():
    assert shorten("twttr") == "twttr"


def test_shorten_numbers():
    assert shorten("0123") == "0123"


def test_shorten_punctuation():
    assert shorten(".,/") == ".,/"
