from typing import List


class Solution:
    def maxActiveSectionsAfterTrade(self, s: str, queries: List[List[int]]) -> List[int]:
        import re
        from bisect import bisect_left, bisect_right
        starts, ends = [], []
        for m in re.finditer("0+", s):
            starts.append(m.start())
            ends.append(m.end()-1)
        n = len(starts)
        sizes = [b-a+1 for a, b in zip(starts, ends)]
        tree = [0]*n + [a+b for a, b in zip(sizes, sizes[1:])] + [0]
        for i in range(n-1, 0, -1):
            tree[i] = max(tree[2*i], tree[2*i+1])
        base = s.count("1")
        ans = []
        for l, r in queries:
            a = bisect_left(ends, l)
            b = bisect_right(starts, r)-1
            gain = 0
            if a < b:
                x = min(sizes[a], ends[a]-l+1)
                y = min(sizes[b], r-starts[b]+1)
                gain = x+y if a+1 == b else max(x+sizes[a+1], sizes[b-1]+y)
                i, j = n+a+1, n+b-1
                while i < j:
                    if i%2:
                        gain = max(gain, tree[i])
                        i += 1
                    if j%2:
                        j -= 1
                        gain = max(gain, tree[j])
                    i //= 2
                    j //= 2
            ans.append(base+gain)
        return ans
