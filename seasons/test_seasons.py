from seasons import calculate_age_in_minutes, days_in__words

def test_one():
    assert calculate_age_in_minutes("2023-09-24") == 525600

def test_two():
    assert days_in_words(525600) == "Five hundred twenty_five thousand, six hundred minutes"
