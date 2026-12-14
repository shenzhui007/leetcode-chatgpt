from typing import List


class Solution:
    def canRemoveAll(self, types: List[int], colors: List[int], groupSize: List[int]) -> bool:
        stack = []
        for t, c in zip(types, colors):
            if not stack or stack[-1][:2] != (t, c):
                stack.append((t, c, 1))
            else:
                stack[-1] = (t, c, stack[-1][2] + 1)
            if stack[-1][2] == groupSize[t]:
                stack.pop()
        return not stack
