from typing import List

class Solution:
    def productQueries(self, n: int, queries: List[List[int]]) -> List[int]:
        mod = 10**9 + 7
        prefix = [0]
        while n:
            bit = n & -n
            prefix.append(prefix[-1] + bit.bit_length() - 1)
            n ^= bit
        powers = [1]
        for _ in range(prefix[-1]):
            powers.append(2 * powers[-1] % mod)
        return [powers[prefix[right + 1] - prefix[left]] for left, right in queries]
