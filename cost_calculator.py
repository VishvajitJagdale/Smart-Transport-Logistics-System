def calculate_cost(distance, vehicle_type):
    vehicles = {
        "Mini Truck": 6,
        "Medium Truck": 8,
        "Heavy Truck": 12
    }

    fuel_cost = distance * vehicles[vehicle_type]
    driver = 500
    maintenance = 300
    toll = 200

    total = fuel_cost + driver + maintenance + toll

    return fuel_cost, driver, maintenance, toll, total