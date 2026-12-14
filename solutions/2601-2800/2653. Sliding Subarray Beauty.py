from typing import List


class Solution:
    def getSubarrayBeauty(self, nums: List[int], k: int, x: int) -> List[int]:
        # Bucket 0 holds -50, and bucket 49 holds -1.
        counts = [0] * 50
        answer = []
        for i, value in enumerate(nums):
            if value < 0:
                counts[value + 50] += 1
            if i >= k and nums[i - k] < 0:
                counts[nums[i - k] + 50] -= 1
            if i + 1 < k:
                continue

            rank = x
            for number, count in enumerate(counts, start=-50):
                rank -= count
                if rank <= 0:
                    answer.append(number)
                    break
            else:
                answer.append(0)
        return answer
