def check_load(vehicle, load):
    capacity = {
        "Mini Truck": 1,
        "Medium Truck": 3,
        "Heavy Truck": 8
    }

    if load <= capacity[vehicle]:
        return True, capacity[vehicle]
    else:
        return False, capacity[vehicle]
