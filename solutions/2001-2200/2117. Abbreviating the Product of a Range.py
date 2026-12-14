from math import log10

class Solution:
    def abbreviateProduct(self, left: int, right: int) -> str:
        product = 1
        twos = fives = 0
        for number in range(left, right + 1):
            while number % 2 == 0:
                twos += 1
                number //= 2
            while number % 5 == 0:
                fives += 1
                number //= 5
            product *= number

        zeros = min(twos, fives)
        product *= (2 ** (twos - zeros)) * (5 ** (fives - zeros))
        if product < 10**10:
            return f'{product}e{zeros}'

        digits = int(log10(product)) + 1
        boundary = 10 ** (digits - 1)
        if product < boundary:
            digits -= 1
        elif product >= 10 * boundary:
            digits += 1
        leading = product // 10 ** (digits - 5)
        trailing = product % 100000
        return f'{leading}...{trailing:05d}e{zeros}'
