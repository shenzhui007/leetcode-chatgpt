from typing import List

class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # create two dictionaries to store the frequency of each element in both arrays
        freq1 = {}
        freq2 = {}
        
        for num in nums1:
            freq1[num] = freq1.get(num, 0) + 1
        
        for num in nums2:
            freq2[num] = freq2.get(num, 0) + 1
        
        # create a list to store the intersection
        intersection = []
        
        # iterate over the keys in freq1 and check if they are present in freq2
        # if so, append the element to the intersection list as many times as it appears in both arrays
        for key in freq1:
            if key in freq2:
                intersection += [key] * min(freq1[key], freq2[key])
        
        return intersection
