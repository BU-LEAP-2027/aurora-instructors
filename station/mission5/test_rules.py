from rules import LIMIT, SMALL_LIMIT, find_alarms, find_small_station_alarms, needs_sealing, percent_to_ppm


def test_normal_air_is_fine():
    assert needs_sealing(800, LIMIT) == False


def test_3999_is_fine():
    assert needs_sealing(3999, LIMIT) == False


def test_exactly_4000_seals():
    assert needs_sealing(4000, LIMIT) == True


def test_terrible_air_seals():
    assert needs_sealing(5200, LIMIT) == True


def test_two_bad_modules_give_two_alarms():
    readings = [
        {"module": "Gym", "co2_ppm": "4500"},
        {"module": "Kitchen", "co2_ppm": "800"},
        {"module": "Greenhouse", "co2_ppm": "5000"},
    ]
    assert find_alarms(readings, LIMIT) == ["Gym", "Greenhouse"]


def test_small_station_exactly_at_limit_seals():
    assert needs_sealing(percent_to_ppm(0.3), SMALL_LIMIT) == True


def test_small_station_just_below_limit_is_fine():
    assert needs_sealing(percent_to_ppm(0.2999), SMALL_LIMIT) == False


def test_small_station_file_gives_two_lab_alarms():
    readings = [
        {"module": "Lab", "co2": "0.08"},
        {"module": "Bunks", "co2": "0.12"},
        {"module": "Lab", "co2": "0.3"},
        {"module": "Bunks", "co2": "0.29"},
        {"module": "Lab", "co2": "0.41"},
        {"module": "Bunks", "co2": "0.27"},
    ]
    assert find_small_station_alarms(readings) == ["Lab", "Lab"]
