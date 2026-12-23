LIMIT = 4000          # Aurora: seal a module at or above this
SMALL_LIMIT = 3000    # the smaller station


def needs_sealing(ppm, limit):
    return ppm >= limit


def percent_to_ppm(percent):
    return percent * 10000


def find_alarms(readings, limit):
    alarms = []
    for row in readings:
        if needs_sealing(float(row["co2_ppm"]), limit):
            alarms.append(row["module"])
    return alarms


def find_small_station_alarms(readings):
    alarms = []
    for row in readings:
        if needs_sealing(percent_to_ppm(float(row["co2"])), SMALL_LIMIT):
            alarms.append(row["module"])
    return alarms
