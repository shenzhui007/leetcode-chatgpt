class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
        digits = str(num)
        answer = 0
        for start in range(len(digits) - k + 1):
            value = int(digits[start:start + k])
            if value and num % value == 0:
                answer += 1
        return answer
