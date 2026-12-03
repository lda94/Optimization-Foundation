from itertools import permutations
from day03.graph import Graph
from day05.algo import dijkstra


def build_grid_graph(size: int = 6, blocked_edges: set[tuple] | None = None) -> Graph:
    """Build an undirected size x size grid graph with weight 1, skipping blocked edges."""
    if blocked_edges is None:
        blocked_edges = set()

    g = Graph()
    # Connect adjacent grid cells (r, c) to (r+1, c) and (r, c+1) with weight 1
    # Skip any edge if (u, v) or (v, u) is in blocked_edges
    for r in range(size):
        for c in range(size):
            u = (r, c)
            if r + 1 < size:
                v = (r + 1, c)
                if (u, v) not in blocked_edges and (v, u) not in blocked_edges:
                    g.add_edge(u, v, 1)

            if c + 1 < size:
                v = (r, c + 1)
                if (u, v) not in blocked_edges and (v, u) not in blocked_edges:
                    g.add_edge(u, v, 1)

    return g


    
def compute_distance_matrix(g: Graph, key_nodes: list[tuple[int, int]]) -> list[list[float]]:
    """Run dijkstra(g, s) from each key node and return an 8x8 shortest-path distance matrix."""
    # key_nodes[0] = depot, key_nodes[1..7] = 7 delivery points
    n = len(key_nodes)
    D = [[0.0] * n for _ in range(n)]

    for i in range(n):
        dist, _ = dijkstra(g, key_nodes[i])
        for j in range(n):
            D[i][j] = dist.get(key_nodes[j], float("inf"))

    return D


def solve_tsp_bruteforce(dist_matrix: list[list[float]]) -> tuple[tuple[int, ...], float]:
    """Evaluate all 7! = 5040 permutations of delivery indices 1..7 starting/ending at 0."""
    best_order = None
    best_length = float("inf")

    for order in permutations(range(1, len(dist_matrix))):
        total_length = dist_matrix[0][order[0]]  # from depot to first delivery
        for i in range(len(order) - 1):
            total_length += dist_matrix[order[i]][order[i + 1]]
        total_length += dist_matrix[order[-1]][0]  # from last delivery back to depot

        if total_length < best_length:
            best_length = total_length
            best_order = order

    # Loop over permutations(range(1, len(dist_matrix)))
    # Total tour length: 0 -> order[0] -> order[1] -> ... -> order[-1] -> 0
    return best_order, best_length


if __name__ == "__main__":
    # 1. Define blocked roads (pairs of adjacent grid coordinates)
    blocked = {
        ((0, 1), (0, 2)),
        ((1, 1), (2, 1)),
        ((2, 3), (2, 4)),
        ((3, 2), (4, 2)),
        ((4, 4), (5, 4)),
    }

    g = build_grid_graph(size=6, blocked_edges=blocked)

    # 2. Define 1 depot + 7 delivery points (8 key nodes total)
    depot = (0, 0)
    deliveries = [(0, 4), (1, 2), (2, 5), (3, 1), (3, 4), (5, 0), (5, 5)]
    key_nodes = [depot] + deliveries

    # 3. Compute 8x8 all-pairs shortest distances via Day 5 Dijkstra
    D = compute_distance_matrix(g, key_nodes)

    # 4. Brute-force all 7! = 5040 routes and print the best tour
    best_order, best_length = solve_tsp_bruteforce(D)
    tour_coords = [depot] + [key_nodes[i] for i in best_order] + [depot]

    print(f"Best visit indices (1..7): {best_order}")
    print(f"Optimal tour coordinates:  {tour_coords}")
    print(f"Optimal tour length:       {best_length}")