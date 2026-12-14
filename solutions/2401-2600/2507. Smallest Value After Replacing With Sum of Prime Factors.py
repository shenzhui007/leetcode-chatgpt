class Solution:
    def smallestValue(self, n: int) -> int:
        while True:
            remaining = n
            total = 0
            divisor = 2
            while divisor * divisor <= remaining:
                while remaining % divisor == 0:
                    total += divisor
                    remaining //= divisor
                divisor += 1
            if remaining > 1:
                total += remaining
            if total == n:
                return n
            n = total
