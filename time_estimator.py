def estimate_time(distance, traffic_level):
    speed = 40  # km/h average

    if traffic_level == "Low":
        factor = 1
    elif traffic_level == "Medium":
        factor = 1.3
    else:
        factor = 1.6

    return round((distance / speed) * factor, 2)
