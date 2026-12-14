class Solution:
    def maxActiveSectionsAfterTrade(self, s: str) -> int:
        from itertools import groupby
        zeros = [sum(1 for _ in group) for c, group in groupby(s) if c == "0"]
        return s.count("1") + max((a+b for a, b in zip(zeros, zeros[1:])), default=0)
