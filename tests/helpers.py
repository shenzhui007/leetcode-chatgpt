"""Minimal LeetCode-style objects for the tested extensionless source files."""

from pathlib import Path
from functools import lru_cache
from typing import List, Optional

from scripts.solutions import discover


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


@lru_cache(None)
def _solution_paths():
    paths = {}
    for problem in discover():
        paths.setdefault(problem.number, []).append(problem.path)
    return paths


def load_solution(number, class_name="Solution", **bindings):
    paths = _solution_paths().get(number, [])
    if len(paths) != 1:
        raise ValueError(f"Expected one solution for {number}, found {len(paths)}")
    path = Path(paths[0])
    namespace = {
        "__name__": f"solution_{number}",
        "__file__": str(path),
        "List": List,
        "Optional": Optional,
        "ListNode": ListNode,
        "TreeNode": TreeNode,
        **bindings,
    }
    # Execute only explicitly selected solutions from this trusted checkout.
    exec(compile(path.read_bytes(), str(path), "exec"), namespace)
    return namespace[class_name]


def linked_list(values):
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def list_values(head):
    result = []
    while head is not None:
        result.append(head.val)
        head = head.next
    return result


def tree_values(root):
    if root is None:
        return None
    return (root.val, tree_values(root.left), tree_values(root.right))
