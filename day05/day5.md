# Day 5 — BFS, DFS, and Dijkstra in Code

## Daily Summary
- Watched MIT 6.006 lectures on Breadth-First Search (BFS), Depth-First Search (DFS), and Dijkstra's shortest-path algorithm.
- Reused `class Graph` from `day03/graph.py` inside `day05/algo.py` to traverse weighted undirected graphs.
- Implemented `bfs(g, s)` using `collections.deque` to compute shortest unweighted edge distances and `dfs(g, s)` using a `set` and stack to record node visit order.
- Implemented `dijkstra(g, s)` using a `heapq` min-heap (skipping stale queue entries) and `path(parent, s, t)` to reconstruct shortest weighted routes.
- Verified all four functions with `assert` tests on a hand-solved 5-node weighted graph and a 10-node graph with an unreachable component.

## Self-Check
- **Why Dijkstra fails with negative edge weights:** Dijkstra greedily assumes that once a node is popped from the priority queue, its shortest distance is finalized; a negative edge encountered later can reduce an already-finalized distance, breaking that invariant.
- **Time complexity of Dijkstra with a binary heap (`heapq`):** $O((V + E) \log V)$ (or $O(E \log V)$ for connected graphs), since each vertex is popped once in $O(\log V)$ and each edge relaxation pushes onto the heap in $O(\log V)$.
- **Graphs where BFS guarantees shortest paths:** Unweighted graphs (or graphs where every edge has equal positive weight), because BFS explores nodes in non-decreasing order of edge count from the source.