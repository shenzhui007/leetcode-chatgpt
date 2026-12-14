class Solution:
    def isPossibleToRearrange(self, s: str, t: str, k: int) -> bool:
        from collections import Counter
        size = len(s) // k

        def blocks(x):
            return Counter(x[i:i+size] for i in range(0, len(x), size))

        return blocks(s) == blocks(t)
