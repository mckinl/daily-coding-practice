# Day 22: Dijkstra shortest path

Finds the shortest distance from a start node to every reachable node in a
weighted graph with non-negative edge weights.

## Approach

- Keep the best known distance for each node, starting with `0` at the start.
- Use a min-heap (`heapq`) as a priority queue so the closest unprocessed
  node is always handled next; once popped with its final distance, that
  distance cannot be improved.
- Relax each outgoing edge: if going through the current node is shorter,
  update the neighbour's distance and push it onto the heap.
- Stale heap entries (pushed before a shorter path was found) are skipped.
- Unreachable nodes never enter the heap, so they are absent from the result.

## Run

```bash
python3 day-22/dijkstra.py
```
