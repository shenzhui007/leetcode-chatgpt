class Solution:
    def numSub(self, s: str) -> int:
        count = run = 0
        for digit in s:
            run = run + 1 if digit == '1' else 0
            count += run
        return count % (10**9 + 7)
