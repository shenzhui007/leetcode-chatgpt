class Solution:
    def numSteps(self, s: str) -> int:
        carry = 0
        steps = 0
        for i in range(len(s) - 1, 0, -1):
            steps += 1
            if int(s[i]) + carry == 1:
                steps += 1
                carry = 1
        return steps + carry
