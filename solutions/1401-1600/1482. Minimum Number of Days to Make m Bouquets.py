from typing import List

class Solution:
    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:
        if m * k > len(bloomDay):
            return -1

        def can_make(day):
            flowers = bouquets = 0
            for bloom in bloomDay:
                if bloom > day:
                    flowers = 0
                else:
                    flowers += 1
                    if flowers == k:
                        bouquets += 1
                        if bouquets == m:
                            return True
                        flowers = 0
            return False

        low, high = min(bloomDay), max(bloomDay)
        while low < high:
            mid = (low + high) // 2
            if can_make(mid):
                high = mid
            else:
                low = mid + 1
        return low
