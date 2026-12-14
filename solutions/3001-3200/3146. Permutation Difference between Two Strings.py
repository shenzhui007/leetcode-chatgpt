class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        position = {ch: i for i, ch in enumerate(s)}
        return sum(abs(position[ch] - i) for i, ch in enumerate(t))
