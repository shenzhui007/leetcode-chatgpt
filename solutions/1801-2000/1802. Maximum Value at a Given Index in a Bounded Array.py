class Solution:
    def maxValue(self, n: int, index: int, maxSum: int) -> int:
        def side(peak, length):
            descending = min(length, peak - 1)
            return descending * (2 * peak - descending - 1) // 2 + length - descending

        low, high = 1, maxSum - n + 1
        while low < high:
            peak = (low + high + 1) // 2
            needed = peak + side(peak, index) + side(peak, n - index - 1)
            if needed <= maxSum:
                low = peak
            else:
                high = peak - 1
        return low
