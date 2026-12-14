class Solution:
    def smallestNumber(self, num: int) -> int:
        digits = sorted(str(abs(num)), reverse=num < 0)
        if num < 0:
            return -int(''.join(digits))
        if num == 0:
            return 0
        first_nonzero = next(i for i, digit in enumerate(digits) if digit != '0')
        digits[0], digits[first_nonzero] = digits[first_nonzero], digits[0]
        return int(''.join(digits))
