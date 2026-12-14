class Solution:
    def findMaximumNumber(self, k: int, x: int) -> int:
        def price(n):
            total = 0
            half = 1 << (x - 1)
            while half <= n:
                cycles, extra = divmod(n + 1, 2 * half)
                total += cycles * half + max(0, extra - half)
                half <<= x
            return total

        low, high = 0, (k + 1) << x
        while low + 1 < high:
            mid = (low + high) // 2
            if price(mid) <= k:
                low = mid
            else:
                high = mid
        return low
