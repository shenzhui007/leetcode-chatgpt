class Solution:
    def numberOfWays(self, s: str) -> int:
        zeros = ones = zero_one = one_zero = total = 0
        for char in s:
            if char == '0':
                total += zero_one
                one_zero += ones
                zeros += 1
            else:
                total += one_zero
                zero_one += zeros
                ones += 1
        return total
