from typing import List

class Solution:
    def restoreString(self, s: str, indices: List[int]) -> str:
        result = [''] * len(s)
        for char, index in zip(s, indices):
            result[index] = char
        return ''.join(result)
