from twttr import shorten


def test_twitter():
    assert shorten('twitter')=='twttr'
def test_formula():
    assert shorten('formula')=='frml'
def test_try():
    assert shorten('try')=='try'

