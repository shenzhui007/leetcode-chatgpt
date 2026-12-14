class Solution:
    def minOperations(self, s: str) -> int:
        return max((97-ord(c))%26 for c in s)
