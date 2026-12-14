from typing import List


class Solution:
    def largestString(self, nums: List[int]) -> List[str]:
        def make(x):
            chars = []
            while x:
                i = min(25, x.bit_length() - 1)
                chars.append(chr(97 + i))
                x -= 1 << i
            return "".join(chars)

        return [make(x) for x in nums]
