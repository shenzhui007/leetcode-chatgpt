from typing import List

class Solution:
    def maxChunksToSorted(self, arr: List[int]) -> int:
        chunks = 0
        max_val = 0
        for i, num in enumerate(arr):
            max_val = max(max_val, num)
            if max_val == i:
                chunks += 1
        return chunks
