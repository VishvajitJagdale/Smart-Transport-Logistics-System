def calculate_savings(normal_cost, optimized_cost):
    saved = normal_cost - optimized_cost
    percent = (saved / normal_cost) * 100
    return round(saved, 2), round(percent, 2)
