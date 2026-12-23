# Day 23: Topological Sort

Orders the nodes of a directed acyclic graph (DAG) so that every edge
`u -> v` places `u` before `v`, using Kahn's algorithm: repeatedly emit
a node with indegree zero and remove its outgoing edges. If some nodes
are never emitted, the graph contains a cycle and a `ValueError` is
raised.

## Run

```bash
python3 day-23/topological_sort.py
```

The script prints a valid ordering for a small course-prerequisite
example and runs a few `assert` self-tests (chain graph, successor-only
nodes, empty graph, and cycle detection).
