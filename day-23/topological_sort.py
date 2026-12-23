"""Day 23: Topological sort (Kahn's algorithm).

Given a directed acyclic graph (DAG) as an adjacency dict, return an
ordering of the nodes such that every edge u -> v places u before v.
Raises ValueError if the graph contains a cycle.
"""

from collections import deque


def topological_sort(graph):
    """Return a topological ordering of `graph`, or raise on a cycle.

    `graph` maps each node to an iterable of its successors. Nodes that
    appear only as successors are included in the result too.
    """
    indegree = {node: 0 for node in graph}
    for successors in graph.values():
        for node in successors:
            indegree.setdefault(node, 0)
            indegree[node] += 1

    # Start with every node that has no incoming edges, in input order
    # so the result is deterministic.
    ready = deque(node for node, degree in indegree.items() if degree == 0)
    order = []

    while ready:
        node = ready.popleft()
        order.append(node)
        for successor in graph.get(node, []):
            indegree[successor] -= 1
            if indegree[successor] == 0:
                ready.append(successor)

    if len(order) != len(indegree):
        raise ValueError("graph contains a cycle")
    return order


if __name__ == "__main__":
    # Course prerequisites: take "math" before "physics", etc.
    courses = {
        "math": ["physics", "cs"],
        "physics": ["engineering"],
        "cs": ["engineering"],
        "engineering": [],
        "english": [],
    }
    result = topological_sort(courses)
    print(result)
    assert set(result) == set(courses)
    assert result.index("math") < result.index("physics")
    assert result.index("math") < result.index("cs")
    assert result.index("physics") < result.index("engineering")
    assert result.index("cs") < result.index("engineering")

    # A simple chain has exactly one valid ordering.
    assert topological_sort({"a": ["b"], "b": ["c"], "c": []}) == ["a", "b", "c"]

    # Nodes mentioned only as successors still appear.
    assert topological_sort({"a": ["b"]}) == ["a", "b"]

    # Empty graph, empty ordering.
    assert topological_sort({}) == []

    # A cycle cannot be ordered.
    try:
        topological_sort({"a": ["b"], "b": ["a"]})
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for cyclic graph")

    print("All tests passed.")
