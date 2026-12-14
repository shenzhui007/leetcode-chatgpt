class Solution:
    def countMagicalPairs(self, s: str) -> int:
        n = len(s)
        right = [None] * n
        nearest = {}
        for i in range(n - 1, -1, -1):
            nearest[s[i]] = i
            pos = sorted(nearest.values()) + [n]
            right[i] = [b - a for a, b in zip(pos, pos[1:])]
        last = {}
        ans = 0
        for i in range(n - 1):
            last[s[i]] = i
            pos = sorted(last.values(), reverse=True) + [-1]
            ans += sum((a - b) * count for a, b, count in zip(pos, pos[1:], right[i + 1]))
        return ans
