class Solution:
    def maxSubstringLength(self, s: str, k: int) -> bool:
        first = {c: s.index(c) for c in set(s)}
        last = {c: s.rindex(c) for c in first}
        intervals = []
        for l in first.values():
            i = r = l
            while i <= r:
                if first[s[i]] < l:
                    break
                r = max(r, last[s[i]])
                i += 1
            else:
                if r-l+1 < len(s):
                    intervals.append((r, l))
        end = -1
        for r, l in sorted(intervals):
            if l > end:
                k -= 1
                end = r
        return k <= 0
