import networkx as nx
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# TRANSPORT NETWORK CREATION
# -------------------------------
G = nx.Graph()

roads = [
    ("Warehouse", "CityA", 10),
    ("CityA", "CityB", 15),
    ("CityB", "CityC", 12),
    ("CityA", "CityC", 30),
    ("CityC", "Destination", 10),
    ("CityB", "Destination", 20)
]

for road in roads:
    G.add_edge(road[0], road[1], weight=road[2])

# -------------------------------
# ROUTE OPTIMIZATION (DIJKSTRA)
# -------------------------------
source = "Warehouse"
destination = "Destination"

shortest_path = nx.dijkstra_path(G, source, destination)
distance = nx.dijkstra_path_length(G, source, destination)

print("Optimal Route:", " → ".join(shortest_path))
print("Total Distance:", distance, "km")

# -------------------------------
# LOGISTICS COST CALCULATION
# -------------------------------
fuel_cost_per_km = 8
driver_cost = 500
maintenance_cost = 300
toll_cost = 200

fuel_cost = distance * fuel_cost_per_km
total_cost = fuel_cost + driver_cost + maintenance_cost + toll_cost

print("\nLogistics Cost Breakdown:")
print("Fuel Cost: ₹", fuel_cost)
print("Driver Cost: ₹", driver_cost)
print("Maintenance Cost: ₹", maintenance_cost)
print("Toll Cost: ₹", toll_cost)
print("Total Transport Cost: ₹", total_cost)

# -------------------------------
# DATA ANALYSIS USING PANDAS
# -------------------------------
data = {
    "Cost Type": ["Fuel", "Driver", "Maintenance", "Toll"],
    "Cost (₹)": [fuel_cost, driver_cost, maintenance_cost, toll_cost]
}

df = pd.DataFrame(data)

# -------------------------------
# VISUALIZATION
# -------------------------------
plt.bar(df["Cost Type"], df["Cost (₹)"])
plt.title("Logistics Cost Distribution")
plt.xlabel("Cost Type")
plt.ylabel("Cost (₹)")
plt.show()

# -------------------------------
# LOW-COST INFRASTRUCTURE SUGGESTIONS
# -------------------------------
print("\nInfrastructure Improvement Suggestions:")
if distance > 40:
    print("- Use alternate routes to reduce congestion")
    print("- Deliver during non-peak hours")
    print("- Improve vehicle load planning")
else:
    print("- Existing infrastructure is sufficient")
    print("- Focus on better scheduling & route planning")