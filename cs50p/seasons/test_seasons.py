from seasons import days_in_words



def test_one():
    assert days_in_words(525600) == "Five hundred twenty-five thousand, six hundred minutes"
