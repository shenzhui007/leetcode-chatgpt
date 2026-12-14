class Solution:
    def findTheLongestBalancedSubstring(self, s: str) -> int:
        zeros = ones = best = 0
        for bit in s:
            if bit == "0":
                if ones:
                    zeros = ones = 0
                zeros += 1
            else:
                ones += 1
                best = max(best, 2 * min(zeros, ones))
        return best
