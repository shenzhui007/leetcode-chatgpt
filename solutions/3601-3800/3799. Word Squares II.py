from typing import List


class Solution:
    def wordSquares(self, words: List[str]) -> List[List[str]]:
        from collections import defaultdict
        start = defaultdict(list)
        ends = defaultdict(list)
        a = sorted(words)
        for w in a:
            start[w[0]].append(w)
            ends[w[0], w[-1]].append(w)
        ans = []
        for t in a:
            for l in start[t[0]]:
                if l == t:
                    continue
                for r in start[t[-1]]:
                    if r in (t, l):
                        continue
                    for b in ends[l[-1], r[-1]]:
                        if b not in (t, l, r):
                            ans.append([t, l, r, b])
        return ans
