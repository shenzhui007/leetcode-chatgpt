class Solution:
    def consecutiveNumbersSum(self, n: int) -> int:
        answer = 0
        length = 1
        # n = length * start + length * (length - 1) / 2.
        while length * (length + 1) // 2 <= n:
            remainder = n - length * (length - 1) // 2
            if remainder % length == 0:
                answer += 1
            length += 1
        return answer
