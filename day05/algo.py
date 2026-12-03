from collections import deque
import heapq
import os
import sys

# Allow importing Graph from ../day03/graph.py
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "day03")))
from graph import Graph


def bfs(g: Graph, s) -> dict:
    # Return a dict mapping each reachable node to its shortest distance in edges from s
    # Use a deque (queue) and a dict `dist = {s: 0}`
    dist = {s: 0}
    q = deque([s])

    while (q):
        u = q.popleft()
        for v in g.neighbors(u):
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)

    return dist


def dfs(g: Graph, s) -> list:
    # Return the visit order of nodes starting from s (as a list)
    # Track visited nodes with a `set` (either iterative with a stack or recursive)
    visited = set()
    order = []
    stack = [s]

    while stack:
        u = stack.pop()
        if u not in visited:
            visited.add(u)
            order.append(u)
            # Reversed so neighbors are popped in the same order as recursive DFS
            for v in reversed(list(g.neighbors(u))):
                if v not in visited:
                    stack.append(v)

    return order


def dijkstra(g: Graph, s) -> tuple[dict, dict]:
    # Return (dist, parent) using heapq
    # dist: {node: shortest_weighted_distance_from_s}
    # parent: {node: previous_node_on_shortest_path} (with parent[s] = None)
    dist = {s: 0}
    parent = {s: None}
    pq = [(0, s)]

    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, float("inf")):
            continue

        for v, w in g.neighbors(u).items():
            new_dist = d + w
            if new_dist < dist.get(v, float("inf")):
                dist[v] = new_dist
                parent[v] = u
                heapq.heappush(pq, (new_dist, v))

    return dist, parent



def path(parent: dict, s, t) -> list:
    # Reconstruct and return the list of nodes from s to t using `parent`
    # Return [] if t is not reachable from s
    if t not in parent:
        return []

    route = []
    curr = t
    while curr is not None:
        route.append(curr)
        curr = parent[curr]

    route.reverse()
    return route if route[0] == s else []



if __name__ == "__main__":
    # =========================================================================
    # 1. 5-Node Weighted Graph (Hand-solvable)
    # Edges:
    #   A --2-- B,  A --6-- C
    #   B --1-- C,  B --5-- D
    #   C --2-- D,  C --8-- E
    #   D --3-- E
    #
    # Hand-solved shortest weighted paths from A:
    #   A: 0 (path: A)
    #   B: 2 (path: A -> B)
    #   C: 3 (path: A -> B -> C)           [Note: direct A->C costs 6, BFS hops = 1]
    #   D: 5 (path: A -> B -> C -> D)      [Note: A->B->D costs 7]
    #   E: 8 (path: A -> B -> C -> D -> E) [Note: A->B->C->E costs 11]
    # =========================================================================
    g5 = Graph()
    g5.add_edge("A", "B", 2)
    g5.add_edge("A", "C", 6)
    g5.add_edge("B", "C", 1)
    g5.add_edge("B", "D", 5)
    g5.add_edge("C", "D", 2)
    g5.add_edge("C", "E", 8)
    g5.add_edge("D", "E", 3)

    # BFS checks (unweighted edge counts)
    assert bfs(g5, "A") == {"A": 0, "B": 1, "C": 1, "D": 2, "E": 2}

    # DFS checks (starts at A, visits all 5 connected nodes once)
    order5 = dfs(g5, "A")
    assert order5[0] == "A"
    assert len(order5) == 5 and set(order5) == {"A", "B", "C", "D", "E"}

    # Dijkstra + path reconstruction checks
    dist5, parent5 = dijkstra(g5, "A")
    assert dist5 == {"A": 0, "B": 2, "C": 3, "D": 5, "E": 8}
    assert path(parent5, "A", "E") == ["A", "B", "C", "D", "E"]
    assert path(parent5, "A", "C") == ["A", "B", "C"]
    assert path(parent5, "A", "Z") == []  # Unreachable node

    # =========================================================================
    # 2. 10-Node Graph (N0..N8 connected + N9 isolated component)
    # =========================================================================
    g10 = Graph()
    edges10 = [
        ("N0", "N1", 4), ("N0", "N2", 2),
        ("N1", "N2", 1), ("N1", "N3", 5),
        ("N2", "N3", 8), ("N2", "N4", 10),
        ("N3", "N4", 2), ("N3", "N5", 6),
        ("N4", "N5", 3), ("N4", "N6", 1),
        ("N5", "N7", 2), ("N6", "N7", 4),
        ("N6", "N8", 7), ("N7", "N8", 2),
    ]
    for u, v, w in edges10:
        g10.add_edge(u, v, w)
    g10.adj["N9"] = {}  # Isolated 10th node (unreachable from N0)

    # BFS checks on 10-node graph
    bfs10 = bfs(g10, "N0")
    assert bfs10["N0"] == 0
    assert bfs10["N3"] == 2
    assert bfs10["N8"] == 4
    assert "N9" not in bfs10

    # DFS checks on 10-node graph
    order10 = dfs(g10, "N0")
    assert order10[0] == "N0"
    assert len(order10) == 9 and "N9" not in order10

    # Dijkstra + path checks on 10-node graph
    # Shortest path N0 -> N2 (2) -> N1 (3) -> N3 (8) -> N4 (10) -> N5 (13) -> N7 (15) -> N8 (17)
    dist10, parent10 = dijkstra(g10, "N0")
    assert dist10["N1"] == 3
    assert dist10["N4"] == 10
    assert dist10["N8"] == 17
    assert "N9" not in dist10
    assert path(parent10, "N0", "N8") == ["N0", "N2", "N1", "N3", "N4", "N6", "N7", "N8"]
    assert path(parent10, "N0", "N9") == []

    print("All tests passed!")