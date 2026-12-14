class Solution:
    def minLength(self, s: str, numOps: int) -> int:
        from itertools import groupby
        diff = sum(int(c) != i % 2 for i, c in enumerate(s))
        if min(diff, len(s)-diff) <= numOps:
            return 1
        runs = [len(list(group)) for _, group in groupby(s)]
        lo, hi = 2, max(runs)
        while lo < hi:
            mid = (lo+hi)//2
            if sum(x//(mid+1) for x in runs) <= numOps:
                hi = mid
            else:
                lo = mid+1
        return lo
