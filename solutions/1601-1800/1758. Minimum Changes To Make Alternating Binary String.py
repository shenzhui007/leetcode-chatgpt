class Solution:
    def minOperations(self, s: str) -> int:
        mismatches = sum(int(char) != i % 2 for i, char in enumerate(s))
        return min(mismatches, len(s) - mismatches)
