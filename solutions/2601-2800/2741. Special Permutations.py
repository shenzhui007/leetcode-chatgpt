from functools import lru_cache
from typing import List


class Solution:
    def specialPerm(self, nums: List[int]) -> int:
        mod = 10**9 + 7
        n = len(nums)
        allowed = [0] * n
        for i, a in enumerate(nums):
            for j, b in enumerate(nums):
                if i != j and (a % b == 0 or b % a == 0):
                    allowed[i] |= 1 << j

        @lru_cache(None)
        def count(last, remaining):
            if not remaining:
                return 1
            choices = allowed[last] & remaining
            total = 0
            while choices:
                bit = choices & -choices
                total += count(bit.bit_length() - 1, remaining ^ bit)
                choices ^= bit
            return total % mod

        full = (1 << n) - 1
        return sum(count(i, full ^ (1 << i)) for i in range(n)) % mod
