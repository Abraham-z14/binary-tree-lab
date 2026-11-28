
from typing import Optional


class TreeNode:
    def __init__(self, val: int):
        self.val = val
        self.left: Optional['TreeNode'] = None
        self.right: Optional['TreeNode'] = None


def max_depth(root: Optional[TreeNode]) -> int:
    """Return maximum tree depth using recursive traversal."""

    def recursive_depth(node):
        if node is None:
            return 0

        left_depth = recursive_depth(node.left)
        right_depth = recursive_depth(node.right)

        return 1 + max(left_depth, right_depth)

    try:
        return recursive_depth(root)

    except RecursionError:
        # Fall back to an explicit stack for extremely deep trees.
        stack = [(root, 1)]
        deepest = 0

        while stack:
            node, depth = stack.pop()

            if node is None:
                continue

            deepest = max(deepest, depth)

            if node.left is not None:
                stack.append((node.left, depth + 1))

            if node.right is not None:
                stack.append((node.right, depth + 1))

        return deepest


def lowest_common_ancestor(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    """Find the lowest common ancestor of two nodes in a BST."""

    def recursive_lca(node):
        if p.val < node.val and q.val < node.val:
            return recursive_lca(node.left)

        if p.val > node.val and q.val > node.val:
            return recursive_lca(node.right)

        return node

    try:
        return recursive_lca(root)

    except RecursionError:
        # Fall back to iteration for extremely deep trees.
        current = root

        while current is not None:
            if p.val < current.val and q.val < current.val:
                current = current.left

            elif p.val > current.val and q.val > current.val:
                current = current.right

            else:
                return current

        raise ValueError("Common ancestor not found.")
