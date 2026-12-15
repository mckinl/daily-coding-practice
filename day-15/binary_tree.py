"""Day 15: binary tree traversal（二叉树遍历）.

Build a small binary tree and walk it three ways: in-order (left,
root, right), pre-order (root, left, right), and post-order (left,
right, root).
"""


class Node:
    """One node of a binary tree."""

    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def inorder(node):
    if node is None:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)


def preorder(node):
    if node is None:
        return []
    return [node.value] + preorder(node.left) + preorder(node.right)


def postorder(node):
    if node is None:
        return []
    return postorder(node.left) + postorder(node.right) + [node.value]


# --- 自测 ---
#        4
#      /   \
#     2     6
#    / \   / \
#   1   3 5   7
tree = Node(4, Node(2, Node(1), Node(3)), Node(6, Node(5), Node(7)))
assert inorder(tree) == [1, 2, 3, 4, 5, 6, 7]
assert preorder(tree) == [4, 2, 1, 3, 6, 5, 7]
assert postorder(tree) == [1, 3, 2, 5, 7, 6, 4]
assert inorder(None) == []
assert preorder(Node(9)) == [9]


if __name__ == "__main__":
    print("inorder  ", inorder(tree))
    print("preorder ", preorder(tree))
    print("postorder", postorder(tree))
