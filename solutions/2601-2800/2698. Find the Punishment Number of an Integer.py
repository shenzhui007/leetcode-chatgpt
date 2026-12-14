class Solution:
    def punishmentNumber(self, n: int) -> int:
        def possible(digits, start, remaining):
            if start == len(digits):
                return remaining == 0
            value = 0
            for end in range(start, len(digits)):
                value = 10 * value + int(digits[end])
                if value > remaining:
                    break
                if possible(digits, end + 1, remaining - value):
                    return True
            return False

        return sum(i * i for i in range(1, n + 1) if possible(str(i * i), 0, i))
