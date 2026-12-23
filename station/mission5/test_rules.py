from rules import find_alarms, needs_sealing


def test_normal_air_is_fine():
    assert needs_sealing(800) == False


def test_3999_is_fine():
    assert needs_sealing(3999) == False


def test_exactly_4000_seals():
    assert needs_sealing(4000) == True


def test_terrible_air_seals():
    assert needs_sealing(5200) == True


def test_two_bad_modules_give_two_alarms():
    readings = [
        {"module": "Gym", "co2_ppm": "4500"},
        {"module": "Kitchen", "co2_ppm": "800"},
        {"module": "Greenhouse", "co2_ppm": "5000"},
    ]
    assert find_alarms(readings) == ["Gym", "Greenhouse"]
