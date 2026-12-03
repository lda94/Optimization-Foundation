import json


class Graph:
    def __init__(self):
        # Store the graph as {node: {neighbor: weight}}
        self.adj = {}

    def add_edge(self, u, v, w):
        # 1. Make sure both u and v exist as keys in self.adj (default to {})
        # 2. Since it's undirected, set self.adj[u][v] = w AND self.adj[v][u] = w
        if u not in self.adj:
            self.adj[u] = {}
        if v not in self.adj:
            self.adj[v] = {}
        self.adj[u][v] = w
        self.adj[v][u] = w

    def neighbors(self, u):
        # Return the neighbors and weights of node u (e.g., self.adj.get(u, {}))
        return self.adj.get(u, {})

    def nodes(self):
        # Return all nodes in the graph (e.g., list(self.adj.keys()))
        return list(self.adj.keys())

    def to_json(self, path):
        # Open `path` in write mode ("w") and save self.adj with json.dump(...)
        with open(path, "w") as f:
            json.dump(self.adj, f, indent=2)

    @classmethod
    def from_json(cls, path):
        # 1. Open `path` in read mode ("r") and load data with json.load(...)
        # 2. Create a new graph: g = cls()
        # 3. Populate g (either set g.adj = data or loop and call g.add_edge)
        # 4. Return g
        with open(path, "r") as f:
            data = json.load(f)

        g = cls()
        g.adj = data

        return g


if __name__ == "__main__":
    g = Graph()
    g.add_edge("A", "B", 4)
    g.add_edge("B", "C", 2)
    g.add_edge("A", "C", 7)

    g.to_json("Day 3/day03/test_graph.json")
    g_loaded = Graph.from_json("Day 3/day03/test_graph.json")

    assert set(g.nodes()) == set(g_loaded.nodes())
    assert g.adj == g_loaded.adj
    assert g_loaded.neighbors("B") == {"A": 4, "C": 2}
    assert g_loaded.neighbors("Z") == {}

    print("All tests passed!")
        