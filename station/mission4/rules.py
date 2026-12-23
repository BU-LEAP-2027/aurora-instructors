LIMIT = 4000    # station rule: seal a module at or above this


def needs_sealing(ppm):
    return ppm >= LIMIT


def find_alarms(readings):
    alarms = []
    for row in readings:
        if needs_sealing(float(row["co2_ppm"])):
            alarms.append(row["module"])
        return alarms
