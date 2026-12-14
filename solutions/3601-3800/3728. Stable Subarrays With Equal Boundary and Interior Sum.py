from typing import List


class Solution:
    def countStableSubarrays(self, capacity: List[int]) -> int:
        from collections import Counter
        from itertools import accumulate
        prefix = list(accumulate(capacity, initial=0))
        freq = Counter()
        ans = 0
        for i in range(2, len(capacity)):
            freq[capacity[i-2], prefix[i-1]] += 1
            x = capacity[i]
            ans += freq[x, prefix[i]-x]
        return ans
