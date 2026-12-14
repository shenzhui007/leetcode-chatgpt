class Solution:
    def maxPower(self, s: str) -> int:
        best = length = 0
        previous = None
        for char in s:
            length = length + 1 if char == previous else 1
            best = max(best, length)
            previous = char
        return best
