from typing import List


class Solution:
    def longestCommonPrefix(self, words: List[str]) -> List[int]:
        def lcp(a, b):
            for i, (x, y) in enumerate(zip(a, b)):
                if x != y:
                    return i
            return min(len(a), len(b))

        n = len(words)
        adj = [lcp(a, b) for a, b in zip(words, words[1:])]
        suffix = [0]*(n+1)
        for i in range(n-2, -1, -1):
            suffix[i] = max(suffix[i+1], adj[i])
        ans = []
        best = 0
        for i in range(n):
            bridge = lcp(words[i-1], words[i+1]) if 0 < i < n-1 else 0
            ans.append(max(best, bridge, suffix[i+1]))
            if i:
                best = max(best, adj[i-1])
        return ans
