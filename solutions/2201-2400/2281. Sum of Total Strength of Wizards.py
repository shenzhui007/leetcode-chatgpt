from typing import List

class Solution:
    def totalStrength(self, strength: List[int]) -> int:
        mod = 10**9 + 7
        length = len(strength)
        left = [-1] * length
        right = [length] * length
        stack = []
        prefix = 0
        sum_of_prefixes = [0, 0]
        for i, value in enumerate(strength):
            while stack and strength[stack[-1]] >= value:
                right[stack.pop()] = i
            if stack:
                left[i] = stack[-1]
            stack.append(i)
            prefix = (prefix + value) % mod
            sum_of_prefixes.append((sum_of_prefixes[-1] + prefix) % mod)

        answer = 0
        for i, value in enumerate(strength):
            low, high = left[i], right[i]
            end_sums = sum_of_prefixes[high + 1] - sum_of_prefixes[i + 1]
            start_sums = sum_of_prefixes[i + 1] - sum_of_prefixes[low + 1]
            contribution = end_sums * (i - low) - start_sums * (high - i)
            answer = (answer + value * contribution) % mod
        return answer
