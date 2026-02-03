def infrastructure_suggestions(distance):
    if distance > 40:
        return [
            "Night-time delivery",
            "Route diversification",
            "Better vehicle load planning",
            "Avoid peak hours instead of road expansion"
        ]
    else:
        return [
            "Current infrastructure is efficient",
            "Focus on scheduling optimization"
        ]