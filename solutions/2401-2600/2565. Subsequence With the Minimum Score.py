class Solution:
    def minimumScore(self, s: str, t: str) -> int:
        # suffix[i] starts the longest suffix of t matched by s[i:].
        suffix = [len(t)] * (len(s) + 1)
        j = len(t)
        for i in range(len(s) - 1, -1, -1):
            if j and s[i] == t[j - 1]:
                j -= 1
            suffix[i] = j

        best = suffix[0]
        prefix = 0
        for i, ch in enumerate(s):
            if prefix < len(t) and ch == t[prefix]:
                prefix += 1
            best = min(best, suffix[i + 1] - prefix)
            if best <= 0:
                return 0
        return best
