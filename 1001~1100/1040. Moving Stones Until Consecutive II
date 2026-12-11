from typing import List


class Solution:
    def numMovesStonesII(self, stones: List[int]) -> List[int]:
        stones = sorted(stones)
        n = len(stones)
        maximum = max(stones[-1]-stones[1], stones[-2]-stones[0]) - n + 2
        minimum = n
        left = 0
        for right in range(n):
            while stones[right]-stones[left]+1 > n:
                left += 1
            count = right-left+1
            if count == n-1 and stones[right]-stones[left]+1 == n-1:
                minimum = min(minimum, 2)
            else:
                minimum = min(minimum, n-count)
        return [minimum, maximum]
