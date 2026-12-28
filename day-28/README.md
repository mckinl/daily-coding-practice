# Day 28: BFS shortest path

Breadth-first search for the shortest path (fewest edges) in an
unweighted graph. A queue explores nodes level by level and a parent
map records how each node was first reached, so the path to the goal
can be rebuilt backwards once it is found.

Run it with:

```bash
python3 day-28/bfs_shortest_path.py
```
