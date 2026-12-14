from typing import List


class Solution:
    def numberOfPairs(self, nums1: List[int], nums2: List[int], queries: List[List[int]]) -> List[int]:
        from collections import Counter
        size = 400
        blocks = [nums2[i:i+size] for i in range(0, len(nums2), size)]
        freq = [dict(Counter(b)) for b in blocks]
        lazy = [0]*len(blocks)
        ans = []
        for q in queries:
            if q[0] == 2:
                targets = [q[1]-x for x in nums1]
                ans.append(sum(f.get(t-d, 0) for f, d in zip(freq, lazy) for t in targets))
                continue
            _, l, r, v = q
            for i in range(l//size, r//size+1):
                b = blocks[i]
                lo = max(0, l-i*size)
                hi = min(len(b), r+1-i*size)
                if lo == 0 and hi == len(b):
                    lazy[i] += v
                else:
                    for j in range(lo, hi):
                        b[j] += v
                    freq[i] = dict(Counter(b))
        return ans
