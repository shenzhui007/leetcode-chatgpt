class Solution:
    def maxOperations(self, s: str) -> int:
        ones = total = 0
        for i, ch in enumerate(s):
            if ch == "1":
                ones += 1
            elif i and s[i - 1] == "1":
                total += ones
        return total
