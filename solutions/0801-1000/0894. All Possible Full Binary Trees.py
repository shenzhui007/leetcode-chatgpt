from functools import lru_cache
from typing import List, Optional


class Solution:
    def allPossibleFBT(self, n: int) -> List[Optional["TreeNode"]]:
        @lru_cache(None)
        def shapes(size):
            if size == 1:
                return ((None, None),)
            if size % 2 == 0:
                return ()
            return tuple(
                (left, right)
                for count in range(1, size - 1, 2)
                for left in shapes(count)
                for right in shapes(size - 1 - count)
            )

        # Build independent nodes rather than sharing mutable subtrees.
        def build(shape):
            if shape is None:
                return None
            left, right = shape
            return TreeNode(0, build(left), build(right))

        return [build(shape) for shape in shapes(n)]
