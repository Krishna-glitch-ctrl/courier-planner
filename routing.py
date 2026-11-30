
import heapq
from typing import Dict, List, Tuple
from data_models import DeliveryGraph


def dijkstra(
    graph: DeliveryGraph, start: str
) -> Tuple[Dict[str, float], Dict[str, str | None]]:
    
    distances: Dict[str, float] = {node: float("inf") for node in graph.get_nodes()}
    previous: Dict[str, str | None] = {node: None for node in graph.get_nodes()}
    distances[start] = 0.0

    
    pq: List[Tuple[float, str]] = [(0.0, start)]

    while pq:
        curr_dist, curr_node = heapq.heappop(pq)

        
        if curr_dist > distances[curr_node]:
            continue

        for neighbor, weight in graph.adj_list.get(curr_node, []):
            new_dist = curr_dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                previous[neighbor] = curr_node
                heapq.heappush(pq, (new_dist, neighbor))

    return distances, previous


def reconstruct_path(
    previous: Dict[str, str | None], start: str, target: str
) -> List[str]:
    """Reconstructs the exact node-by-node shortest path from start to target."""
    path: List[str] = []
    curr: str | None = target
    while curr is not None:
        path.append(curr)
        curr = previous[curr]
    path.reverse()
    return path if path and path[0] == start else []


def build_distance_matrix(
    graph: DeliveryGraph, stops: List[str]
) -> Tuple[Dict[str, Dict[str, float]], Dict[str, Dict[str, List[str]]]]:
   
    dist_matrix: Dict[str, Dict[str, float]] = {}
    path_matrix: Dict[str, Dict[str, List[str]]] = {}

    for src in stops:
        dists, prevs = dijkstra(graph, src)
        dist_matrix[src] = {dst: dists[dst] for dst in stops}
        path_matrix[src] = {dst: reconstruct_path(prevs, src, dst) for dst in stops}

    return dist_matrix, path_matrix


def nearest_neighbor_tsp(
    stops: List[str],
    dist_matrix: Dict[str, Dict[str, float]],
    depot: str = "Depot",
) -> Tuple[List[str], float]:
    
    unvisited = set(stops)
    unvisited.discard(depot)

    route = [depot]
    current = depot
    total_distance = 0.0

    while unvisited:
        nearest_stop = min(unvisited, key=lambda node: dist_matrix[current][node])
        step_dist = dist_matrix[current][nearest_stop]
        if step_dist == float("inf"):
            break  # Safeguard if a node is unreachable
        total_distance += step_dist
        route.append(nearest_stop)
        unvisited.remove(nearest_stop)
        current = nearest_stop

    # Return to Depot
    return_dist = dist_matrix[current][depot]
    if return_dist != float("inf"):
        total_distance += return_dist
        route.append(depot)

    return route, total_distance