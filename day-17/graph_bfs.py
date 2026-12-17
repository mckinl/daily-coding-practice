"""Day 17: Graph breadth-first search (BFS).

BFS explores a graph level by level using a queue, which makes it
ideal for finding the shortest path (in edges) in an unweighted graph.
"""

from collections import deque


def bfs_order(graph, start):
    """Return nodes in the order BFS first visits them from ``start``."""
    visited = {start}
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph.get(node, []):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return order


def shortest_path(graph, start, goal):
    """Return the shortest path from ``start`` to ``goal``, or None."""
    if start == goal:
        return [start]
    visited = {start}
    queue = deque([[start]])
    while queue:
        path = queue.popleft()
        for neighbour in graph.get(path[-1], []):
            if neighbour in visited:
                continue
            new_path = path + [neighbour]
            if neighbour == goal:
                return new_path
            visited.add(neighbour)
            queue.append(new_path)
    return None


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F"],
        "D": [],
        "E": ["F"],
        "F": [],
        "G": [],  # disconnected node
    }

    assert bfs_order(graph, "A") == ["A", "B", "C", "D", "E", "F"]
    assert bfs_order(graph, "F") == ["F"]
    assert shortest_path(graph, "A", "F") == ["A", "C", "F"]
    assert shortest_path(graph, "A", "A") == ["A"]
    assert shortest_path(graph, "A", "G") is None

    print("BFS order from A:", bfs_order(graph, "A"))
    print("Shortest path A -> F:", shortest_path(graph, "A", "F"))
    print("All tests passed.")
