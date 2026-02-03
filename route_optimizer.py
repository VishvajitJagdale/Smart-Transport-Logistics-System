import networkx as nx

def get_optimized_route(source, destination, traffic_factor):
    G = nx.Graph()

    roads = [
        ("Warehouse", "CityA", 10),
        ("CityA", "CityB", 15),
        ("CityB", "CityC", 12),
        ("CityA", "CityC", 30),
        ("CityC", "Destination", 10),
        ("CityB", "Destination", 20)
    ]

    for r in roads:
        G.add_edge(r[0], r[1], weight=r[2] * traffic_factor)

    path = nx.dijkstra_path(G, source, destination)
    distance = nx.dijkstra_path_length(G, source, destination)

    return path, distance