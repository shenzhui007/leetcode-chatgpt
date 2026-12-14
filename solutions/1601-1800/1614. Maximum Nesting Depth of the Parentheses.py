class Solution:
    def maxDepth(self, s: str) -> int:
        depth = highest = 0
        for char in s:
            if char == '(':
                depth += 1
                highest = max(highest, depth)
            elif char == ')':
                depth -= 1
        return highest
