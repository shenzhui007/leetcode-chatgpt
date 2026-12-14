from typing import List

class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # Initialize pointers for nums1 and nums2
        i = m - 1
        j = n - 1
        # Initialize a pointer for the result array
        k = m + n - 1
        # While both pointers are non-negative
        while i >= 0 and j >= 0:
            # If the element in nums1 is greater than the element in nums2, copy it to the result array
            if nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            # If the element in nums2 is greater than the element in nums1, copy it to the result array
            else:
                nums1[k] = nums2[j]
                j -= 1
            k -= 1
        # If there are any elements left in nums2, copy them to the result array
        while j >= 0:
            nums1[k] = nums2[j]
            j -= 1
            k -= 1
