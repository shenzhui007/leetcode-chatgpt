from typing import List


class Solution:
    def minMaxSubarraySum(self, nums: List[int], k: int) -> int:
        def total(sign):
            stack = []
            ans = 0
            for i in range(len(nums)+1):
                while stack and (i == len(nums) or sign*nums[stack[-1]] <= sign*nums[i]):
                    j = stack.pop()
                    a = min(k, j - (stack[-1] if stack else -1))
                    b = min(k, i-j)
                    extra = max(0, a+b-k-1)
                    ans += nums[j] * (a*b - extra*(extra+1)//2)
                stack.append(i)
            return ans

        return total(1) + total(-1)
