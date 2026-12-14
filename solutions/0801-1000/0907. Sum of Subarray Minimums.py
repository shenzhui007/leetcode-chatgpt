from typing import List


class Solution:
    def sumSubarrayMins(self, arr: List[int]) -> int:
        mod = 10**9 + 7
        stack = []
        answer = 0
        for right in range(len(arr) + 1):
            while stack and (right == len(arr) or arr[stack[-1]] >= arr[right]):
                i = stack.pop()
                left = stack[-1] if stack else -1
                answer = (answer + arr[i] * (i - left) * (right - i)) % mod
            stack.append(right)
        return answer
