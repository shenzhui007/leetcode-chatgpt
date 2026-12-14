class Solution:
    def minFlips(self, s: str) -> int:
        ones = s.count("1")
        best = min(len(s)-ones, max(0, ones-1))
        if len(s) > 1:
            best = min(best, s[1:-1].count("1")+(s[0]=="0")+(s[-1]=="0"))
        return best
