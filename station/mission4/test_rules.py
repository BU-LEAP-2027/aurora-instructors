from rules import needs_sealing


def test_normal_air_is_fine():
    assert needs_sealing(800) == False


def test_3999_is_fine():
    assert needs_sealing(3999) == False


def test_exactly_4000_seals():
    assert needs_sealing(4000) == True


def test_terrible_air_seals():
    assert needs_sealing(5200) == True
