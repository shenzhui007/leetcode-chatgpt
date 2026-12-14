from typing import List


class Solution:
    def findXSum(self, nums: List[int], k: int, x: int) -> List[int]:
        from collections import Counter
        keys = sorted(((f, v) for v, c in Counter(nums).items() for f in range(1, c + 1)), reverse=True)
        rank = {key: i for i, key in enumerate(keys, 1)}
        n = len(keys)
        counts = [0] * (n + 1)
        sums = [0] * (n + 1)
        freq = Counter()

        def update(v, change):
            for sign in (-1, 1):
                if sign == 1:
                    freq[v] += change
                f = freq[v]
                if f:
                    i = rank[f, v]
                    while i <= n:
                        counts[i] += sign
                        sums[i] += sign * v * f
                        i += i & -i

        result = []
        for j, v in enumerate(nums):
            update(v, 1)
            if j >= k:
                update(nums[j - k], -1)
            if j >= k - 1:
                i = total = 0
                need = x
                bit = 1 << (n.bit_length() - 1)
                while bit:
                    b = i + bit
                    if b <= n and counts[b] <= need:
                        need -= counts[b]
                        total += sums[b]
                        i = b
                    bit >>= 1
                result.append(total)
        return result
