from typing import List

class Solution:
    def maxRunTime(self, n: int, batteries: List[int]) -> int:
        low, high = 0, sum(batteries) // n
        while low < high:
            runtime = (low + high + 1) // 2
            available = sum(min(capacity, runtime) for capacity in batteries)
            if available >= n * runtime:
                low = runtime
            else:
                high = runtime - 1
        return low
