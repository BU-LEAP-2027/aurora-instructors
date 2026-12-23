from dog_rules import is_puppy


def test_one_year_old_is_a_puppy():
    assert is_puppy(1) == True          # assert = I promise this is true


def test_exactly_two_is_not_a_puppy():
    assert is_puppy(2) == False
