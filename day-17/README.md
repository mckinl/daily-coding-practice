# Day 17: Graph BFS

Breadth-first search (BFS) explores a graph level by level using a
queue (`collections.deque`): visit a node, then enqueue all of its
unvisited neighbours. Because nodes are reached in order of distance
from the start, BFS also finds the shortest path (in edges) in an
unweighted graph.

## Approach

- `bfs_order(graph, start)` — track visited nodes in a set, pop from
  the left of the queue, and append each newly seen neighbour.
- `shortest_path(graph, start, goal)` — same traversal, but the queue
  holds whole paths; the first path that reaches the goal is shortest.
  Returns `None` when the goal is unreachable.

## Run

```bash
python3 day-17/graph_bfs.py
```
