from typing import List

class Solution:
    def findPairs(self, nums: List[int], k: int) -> int:
        if k < 0:
            return 0
        
        count = 0
        if k == 0:
            freq_map = {}
            for num in nums:
                freq_map[num] = freq_map.get(num, 0) + 1
            for freq in freq_map.values():
                if freq > 1:
                    count += 1
        else:
            nums_set = set(nums)
            for num in nums_set:
                if num + k in nums_set:
                    count += 1
        
        return count
