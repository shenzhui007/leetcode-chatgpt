class Solution:
    def longestAwesome(self, s: str) -> int:
        first = [-2] * (1 << 10)
        first[0] = -1
        mask = best = 0
        bits = [1 << i for i in range(10)]
        for index, digit in enumerate(s):
            mask ^= bits[int(digit)]
            if first[mask] == -2:
                first[mask] = index
            best = max(best, index - first[mask])
            for bit in bits:
                previous = first[mask ^ bit]
                if previous != -2:
                    best = max(best, index - previous)
        return best
