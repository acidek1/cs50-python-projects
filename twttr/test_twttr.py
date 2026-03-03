from twttr import shorten_words


def test_shorten_words():
  assert shorten_words("twitter") == "twttr"
