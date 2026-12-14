class Solution:
    def maxSubstrings(self, word: str) -> int:
        first = {}
        ans = 0
        for i, c in enumerate(word):
            if i - first.setdefault(c, i) >= 3:
                ans += 1
                first.clear()
        return ans
