from math import comb, isqrt

class Solution:
    def idealArrays(self, n: int, maxValue: int) -> int:
        mod = 10**9 + 7
        smallest_factor = list(range(maxValue + 1))
        for factor in range(2, isqrt(maxValue) + 1):
            if smallest_factor[factor] == factor:
                for value in range(factor * factor, maxValue + 1, factor):
                    if smallest_factor[value] == value:
                        smallest_factor[value] = factor

        choices = [comb(n + exponent - 1, exponent) % mod
                   for exponent in range(maxValue.bit_length())]
        answer = 1
        for final_value in range(2, maxValue + 1):
            value = final_value
            count = 1
            while value > 1:
                factor = smallest_factor[value]
                exponent = 0
                while value % factor == 0:
                    value //= factor
                    exponent += 1
                count = count * choices[exponent] % mod
            answer = (answer + count) % mod
        return answer
