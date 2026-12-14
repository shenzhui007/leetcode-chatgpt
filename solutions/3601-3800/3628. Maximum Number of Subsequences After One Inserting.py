class Solution:
    def numOfSubsequences(self, s: str) -> int:
        right = s.count("T")
        left = lc = ct = extra = base = 0
        for c in s:
            if c == "L":
                left += 1
            elif c == "C":
                lc += left
                ct += right
            elif c == "T":
                base += lc
                right -= 1
            extra = max(extra, left*right)
        return base+max(extra, lc, ct)
