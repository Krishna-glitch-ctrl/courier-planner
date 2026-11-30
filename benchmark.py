

import random
import time
import matplotlib.pyplot as plt

from data_models import DeliveryGraph, Parcel
from prioritization import knapsack_packing, merge_sort_parcels
from routing import build_distance_matrix, nearest_neighbor_tsp


def generate_synthetic_data(
    num_parcels: int, num_nodes: int
) -> tuple[DeliveryGraph, list[Parcel]]:
    """Generates a connected random city graph and random parcel list."""
    random.seed(42)
    graph = DeliveryGraph()
    nodes = ["Depot"] + [f"Node_{i}" for i in range(1, num_nodes)]

    # 1. Guarantee graph connectivity via a random spanning chain
    for i in range(len(nodes) - 1):
        graph.add_edge(nodes[i], nodes[i + 1], round(random.uniform(1.0, 10.0), 1))

    # 2. Add extra random edges for realistic road density
    extra_edges = num_nodes * 2
    for _ in range(extra_edges):
        u, v = random.sample(nodes, 2)
        if u != v:
            graph.add_edge(u, v, round(random.uniform(1.0, 15.0), 1))

    # 3. Generate random parcels
    parcels = [
        Parcel(
            parcel_id=f"P-{i}",
            destination=random.choice(nodes[1:]),
            weight=random.randint(1, 8),
            priority=random.randint(1, 10),
            deadline=round(random.uniform(1.0, 12.0), 1),
        )
        for i in range(num_parcels)
    ]
    return graph, parcels


def run_benchmarks() -> None:
    # (Dataset Label, Number of Parcels, Number of Graph Nodes, Van Capacity)
    test_configs = [
        ("Small (10)", 10, 10, 25),
        ("Medium-S (50)", 50, 25, 50),
        ("Medium (100)", 100, 50, 100),
        ("Large-M (250)", 250, 100, 150),
        ("Large (500)", 500, 200, 200),
    ]

    labels = []
    sort_times = []
    dp_times = []
    dijkstra_times = []
    tsp_times = []

    print("=" * 80)
    print("              PHASE 4: ALGORITHM RUNTIME BENCHMARK (ms)              ")
    print("=" * 80)
    print(f"{'Dataset':<16} | {'MergeSort':>10} | {'Knapsack DP':>12} | {'Dijkstra':>10} | {'NN-TSP':>10}")
    print("-" * 80)

    for label, n_parcels, n_nodes, capacity in test_configs:
        graph, parcels = generate_synthetic_data(n_parcels, n_nodes)

        # 1. Measure Merge Sort
        t0 = time.perf_counter()
        sorted_parcels = merge_sort_parcels(parcels)
        t_sort = (time.perf_counter() - t0) * 1000

        # 2. Measure 0/1 Knapsack DP
        t0 = time.perf_counter()
        selected, _, _, _ = knapsack_packing(sorted_parcels, capacity)
        t_dp = (time.perf_counter() - t0) * 1000

        # 3. Measure Dijkstra All-Pairs Matrix for selected stops
        stops = ["Depot"] + sorted(list({p.destination for p in selected}))
        t0 = time.perf_counter()
        dist_matrix, _ = build_distance_matrix(graph, stops)
        t_dijkstra = (time.perf_counter() - t0) * 1000

        # 4. Measure Nearest-Neighbor TSP
        t0 = time.perf_counter()
        nearest_neighbor_tsp(stops, dist_matrix, "Depot")
        t_tsp = (time.perf_counter() - t0) * 1000

        labels.append(f"{n_parcels}P / {n_nodes}N")
        sort_times.append(t_sort)
        dp_times.append(t_dp)
        dijkstra_times.append(t_dijkstra)
        tsp_times.append(t_tsp)

        print(
            f"{label:<16} | {t_sort:>8.3f}ms | {t_dp:>10.3f}ms | "
            f"{t_dijkstra:>8.3f}ms | {t_tsp:>8.3f}ms"
        )

    print("=" * 80)

    # Plot runtime comparison chart
    plt.figure(figsize=(10, 6))
    plt.plot(labels, sort_times, marker="o", linewidth=2, label="Merge Sort O(n log n)")
    plt.plot(labels, dp_times, marker="s", linewidth=2, label="0/1 Knapsack DP O(nW)")
    plt.plot(labels, dijkstra_times, marker="^", linewidth=2, label="Dijkstra Matrix O(k(V+E)logV)")
    plt.plot(labels, tsp_times, marker="d", linewidth=2, label="Nearest-Neighbor TSP O(k^2)")

    plt.title("Intelligent Courier System: Runtime Scaling Across Input Sizes", fontsize=13)
    plt.xlabel("Dataset Size (Parcels / Graph Nodes)", fontsize=11)
    plt.ylabel("Execution Time (milliseconds)", fontsize=11)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()

    output_file = "runtime_comparison.png"
    plt.savefig(output_file, dpi=300)
    print(f"\nRuntime chart saved successfully as '{output_file}'.")
    plt.show()


if __name__ == "__main__":
    run_benchmarks()