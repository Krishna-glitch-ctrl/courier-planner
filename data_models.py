

from dataclasses import dataclass
from typing import Dict, List, Tuple


@dataclass
class Parcel:
    parcel_id: str
    destination: str
    weight: int          # Weight in kg (integer for 0/1 Knapsack DP indexing)
    priority: int        # Urgency score from 1 (lowest) to 10 (highest)
    deadline: float      # Delivery deadline in hours from dispatch


class DeliveryGraph:

    def __init__(self) -> None:
        self.adj_list: Dict[str, List[Tuple[str, float]]] = {}

    def add_node(self, node: str) -> None:
        if node not in self.adj_list:
            self.adj_list[node] = []

    def add_edge(self, u: str, v: str, distance: float) -> None:
        self.add_node(u)
        self.add_node(v)
        self.adj_list[u].append((v, distance))
        self.adj_list[v].append((u, distance))

    def get_nodes(self) -> List[str]:
        return list(self.adj_list.keys())

    def display(self) -> None:
        print("Graph Representation (Adjacency List):")
        for node, neighbors in self.adj_list.items():
            formatted = ", ".join([f"{nbr} ({dist} km)" for nbr, dist in neighbors])
            print(f"  {node} -> {formatted}")