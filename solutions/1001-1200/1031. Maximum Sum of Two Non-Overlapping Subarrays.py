from typing import List


class Solution:
    def maxSumTwoNoOverlap(self, nums: List[int], firstLen: int, secondLen: int) -> int:
        prefix = [0]
        for value in nums:
            prefix.append(prefix[-1] + value)

        def ordered(a, b):
            best_left = answer = 0
            for end in range(a+b, len(prefix)):
                split = end-b
                best_left = max(best_left, prefix[split]-prefix[split-a])
                answer = max(answer, best_left+prefix[end]-prefix[split])
            return answer

        return max(ordered(firstLen, secondLen), ordered(secondLen, firstLen))
