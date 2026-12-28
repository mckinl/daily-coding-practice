"""Day 28: breadth-first search shortest path in an unweighted graph."""

from collections import deque


def bfs_shortest_path(graph, start, goal):
    """Return the shortest path from start to goal as a list, or None.

    graph maps a node to an iterable of its neighbours. BFS explores
    level by level, so the first time it reaches goal it has used the
    fewest edges possible.
    """
    if start == goal:
        return [start]
    queue = deque([start])
    parent = {start: None}
    while queue:
        node = queue.popleft()
        for neighbour in graph.get(node, []):
            if neighbour in parent:
                continue
            parent[neighbour] = node
            if neighbour == goal:
                path = [goal]
                while parent[path[-1]] is not None:
                    path.append(parent[path[-1]])
                return path[::-1]
            queue.append(neighbour)
    return None


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F"],
        "D": [],
        "E": ["F"],
        "F": ["G"],
        "G": [],
        "H": [],
    }
    assert bfs_shortest_path(graph, "A", "G") == ["A", "C", "F", "G"]
    assert bfs_shortest_path(graph, "A", "A") == ["A"]
    assert bfs_shortest_path(graph, "A", "H") is None
    assert bfs_shortest_path(graph, "G", "A") is None
    print("All tests passed.")
