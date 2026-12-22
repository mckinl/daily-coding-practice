"""Day 22: Dijkstra's shortest path on a weighted graph."""

import heapq
import math


def dijkstra(graph, start):
    """Return shortest distances from start to every reachable node.

    graph: dict mapping node -> list of (neighbour, weight), weights >= 0.
    Unreachable nodes are omitted from the result.
    """
    distances = {start: 0}
    heap = [(0, start)]
    while heap:
        dist, node = heapq.heappop(heap)
        if dist > distances.get(node, math.inf):
            continue  # stale heap entry
        for neighbour, weight in graph.get(node, []):
            new_dist = dist + weight
            if new_dist < distances.get(neighbour, math.inf):
                distances[neighbour] = new_dist
                heapq.heappush(heap, (new_dist, neighbour))
    return distances


if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("D", 1)],
        "C": [("B", 2), ("D", 5)],
        "D": [],
        "E": [],  # unreachable from A
    }
    result = dijkstra(graph, "A")
    assert result == {"A": 0, "C": 1, "B": 3, "D": 4}, result
    assert dijkstra(graph, "D") == {"D": 0}
    assert dijkstra({}, "X") == {"X": 0}
    assert "E" not in result
    print("shortest distances from A:", result)
    print("all tests passed")
