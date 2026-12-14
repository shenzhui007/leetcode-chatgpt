from typing import List


class Solution:
    def longestCommonPrefix(self, words: List[str], k: int) -> List[int]:
        from itertools import takewhile
        from operator import eq
        n = len(words)
        ans = [0]*n
        if n <= k:
            return ans
        order = sorted(range(n), key=words.__getitem__)

        def common(i, j):
            a, b = words[order[i]], words[order[j]]
            return sum(1 for _ in takewhile(lambda t: eq(*t), zip(a, b)))

        best, start = max((common(i, i+k-1), i) for i in range(n-k+1))
        other = max((common(i, i+k) for i in range(n-k)), default=0)
        for i in range(n-k+1):
            if i+k <= start or i >= start+k:
                other = max(other, common(i, i+k-1))
        for i, idx in enumerate(order):
            ans[idx] = other if start <= i < start+k else best
        return ans
