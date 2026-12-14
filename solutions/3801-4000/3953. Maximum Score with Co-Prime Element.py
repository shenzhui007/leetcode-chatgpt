from typing import List


class Solution:
    def maxScore(self, nums: List[int], maxVal: int) -> int:
        m = max(max(nums), maxVal)
        freq = [0]*(m+1)
        for x in nums:
            freq[x] += 1
        coprime = [0]*(m+1)
        mu = [0]*(m+1)
        mu[1] = 1
        for d in range(1, m+1):
            if mu[d]:
                count = sum(freq[d::d])*mu[d]
                coprime[d] += count
                for j in range(2*d, m+1, d):
                    mu[j] -= mu[d]
                    coprime[j] += count
        best = int(freq[1] > 0)
        for x in range(2, m+1):
            bad = len(nums)-coprime[x]
            if freq[x]:
                best = max(best, x-bad+1)
            elif x <= maxVal:
                best = max(best, x-max(1, bad))
        return best
