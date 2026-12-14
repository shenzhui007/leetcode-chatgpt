from typing import List


class Solution:
    def maximumScore(self, nums: List[int], k: int) -> int:
        limit = max(nums)
        score = [0] * (limit + 1)
        for p in range(2, limit + 1):
            if score[p] == 0:
                for multiple in range(p, limit + 1, p):
                    score[multiple] += 1

        n = len(nums)
        left = [-1] * n
        right = [n] * n
        stack = []
        for i, x in enumerate(nums):
            # Ties go to the leftmost index, so only a larger score ends its range.
            while stack and score[nums[stack[-1]]] < score[x]:
                right[stack.pop()] = i
            if stack:
                left[i] = stack[-1]
            stack.append(i)

        mod = 1_000_000_007
        answer = 1
        for i in sorted(range(n), key=nums.__getitem__, reverse=True):
            uses = min(k, (i - left[i]) * (right[i] - i))
            answer = answer * pow(nums[i], uses, mod) % mod
            k -= uses
            if not k:
                break
        return answer
