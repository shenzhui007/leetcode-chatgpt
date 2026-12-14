from typing import List


class Solution:
    def validSubarrays(self, nums: List[int], k: int, queries: List[List[int]]) -> List[bool]:
        def starts(limit):
            freq = {}
            left = 0
            result = []
            for x in nums:
                freq[x] = freq.get(x, 0) + 1
                while len(freq) > limit:
                    y = nums[left]
                    left += 1
                    freq[y] -= 1
                    if not freq[y]:
                        del freq[y]
                result.append(left)
            return result

        lo, hi = starts(k), starts(k - 1)
        blocks = [0] * (1 + max(nums) // 1024)
        states = {tuple(blocks): 0}
        ids = [0]
        for x in nums:
            i, bit = divmod(x, 1024)
            blocks[i] ^= 1 << bit
            ids.append(states.setdefault(tuple(blocks), len(states)))
        return [lo[r] <= l < hi[r] and ids[l] == ids[r + 1] for l, r in queries]
