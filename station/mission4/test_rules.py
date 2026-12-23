from rules import needs_sealing


def test_normal_air_is_fine():
    assert needs_sealing(800) == False
