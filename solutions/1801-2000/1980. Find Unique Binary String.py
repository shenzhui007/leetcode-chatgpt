from typing import List

class Solution:
    def findDifferentBinaryString(self, nums: List[str]) -> str:
        return ''.join('1' if s[i] == '0' else '0' for i,s in enumerate(nums))
