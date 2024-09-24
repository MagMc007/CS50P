from seasons import calculate_age_in_minutes, days_in_words

def test_one():
    assert calculate_age_in_minutes("2023-09-24") == 527040

def test_two():
    assert days_in_words(525600) == "Five hundred twenty-five thousand, six hundred minutes"
