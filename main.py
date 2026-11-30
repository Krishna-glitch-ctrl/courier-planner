

from data_models import DeliveryGraph, Parcel
from prioritization import knapsack_packing, merge_sort_parcels, print_dp_table
from routing import build_distance_matrix, nearest_neighbor_tsp


def create_sample_city_graph() -> DeliveryGraph:
    
    graph = DeliveryGraph()
    edges = [
        ("Depot", "Hub_A", 4.0),
        ("Depot", "Hub_B", 7.0),
        ("Hub_A", "Hub_B", 2.0),
        ("Hub_A", "Hub_C", 5.0),
        ("Hub_B", "Hub_D", 3.0),
        ("Hub_C", "Hub_D", 2.0),
        ("Hub_C", "Hub_E", 4.0),
        ("Hub_D", "Hub_E", 6.0),
    ]
    for u, v, dist in edges:
        graph.add_edge(u, v, dist)
    return graph


def create_sample_parcels() -> list[Parcel]:
    """Creates a sample list of incoming courier parcels."""
    return [
        Parcel("PKG-101", "Hub_C", weight=4, priority=8, deadline=3.0),
        Parcel("PKG-102", "Hub_A", weight=3, priority=5, deadline=5.0),
        Parcel("PKG-103", "Hub_E", weight=6, priority=10, deadline=2.0),
        Parcel("PKG-104", "Hub_B", weight=2, priority=6, deadline=2.0),
        Parcel("PKG-105", "Hub_D", weight=5, priority=9, deadline=4.0),
        Parcel("PKG-106", "Hub_A", weight=3, priority=4, deadline=6.0),
        Parcel("PKG-107", "Hub_E", weight=2, priority=7, deadline=3.0),
    ]


def main() -> None:
    VAN_CAPACITY = 15  # Maximum van payload in kg
    DEPOT = "Depot"

    print("=" * 65)
    print("        INTELLIGENT COURIER PLANNING SYSTEM (CAPSTONE)        ")
    print("=" * 65)

    # --- PHASE 1: Problem & Graph Initialization ---
    print("\n[PHASE 1] Initializing Delivery Network & Parcel Inventory")
    city_graph = create_sample_city_graph()
    parcels = create_sample_parcels()
    city_graph.display()
    print(f"\nVan Max Capacity: {VAN_CAPACITY} kg | Total Incoming Parcels: {len(parcels)}")

    # --- PHASE 2: Merge Sort & 0/1 Knapsack DP ---
    print("\n" + "=" * 65)
    print("[PHASE 2] Package Prioritization (Merge Sort) & Packing (DP)")
    print("=" * 65)

    sorted_parcels = merge_sort_parcels(parcels)
    print("\nSorted Parcels (By Earliest Deadline, then Highest Priority):")
    for p in sorted_parcels:
        print(
            f"  {p.parcel_id} | Dest: {p.destination:<6} | "
            f"Deadline: {p.deadline:>4.1f}h | Priority: {p.priority:>2} | Weight: {p.weight} kg"
        )

    selected_parcels, max_priority, total_weight, dp_table = knapsack_packing(
        sorted_parcels, VAN_CAPACITY
    )

    print_dp_table(dp_table, sorted_parcels)

    print("\nOptimal Packing Plan Selected:")
    for p in selected_parcels:
        print(f"  [PACKED] {p.parcel_id} -> {p.destination} ({p.weight} kg, Priority {p.priority})")
    print(f"Summary: Packed {len(selected_parcels)}/{len(parcels)} parcels | "
          f"Total Weight: {total_weight}/{VAN_CAPACITY} kg | Total Priority Score: {max_priority}")

    # --- PHASE 3: Dijkstra & Nearest-Neighbor TSP ---
    print("\n" + "=" * 65)
    print("[PHASE 3] Shortest Paths (Dijkstra) & Route Optimization (TSP)")
    print("=" * 65)

    unique_destinations = sorted(list({p.destination for p in selected_parcels}))
    required_stops = [DEPOT] + unique_destinations
    print(f"\nRequired Delivery Stops: {required_stops}")

    dist_matrix, path_matrix = build_distance_matrix(city_graph, required_stops)

    print("\nShortest Paths from Depot (Dijkstra's Algorithm):")
    for dest in unique_destinations:
        path_str = " -> ".join(path_matrix[DEPOT][dest])
        print(f"  Depot to {dest:<6}: {dist_matrix[DEPOT][dest]:>4.1f} km  (Path: {path_str})")

    final_route, total_route_km = nearest_neighbor_tsp(required_stops, dist_matrix, DEPOT)

    print("\nFinal Ordered Delivery Route (Nearest-Neighbor TSP):")
    print(f"  Stop Sequence : {' -> '.join(final_route)}")
    print("  Turn-by-Turn  :")
    for i in range(len(final_route) - 1):
        u, v = final_route[i], final_route[i + 1]
        leg_path = " -> ".join(path_matrix[u][v])
        print(f"    Leg {i + 1}: {u} to {v} ({dist_matrix[u][v]:.1f} km via [{leg_path}])")

    print(f"\nTOTAL ROUTE DISTANCE: {total_route_km:.2f} km")
    print("=" * 65)


if __name__ == "__main__":
    main()