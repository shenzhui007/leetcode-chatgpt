from typing import List

class Solution:
    def maxArea(self, height: List[int]) -> int:
        # Initialize variables to keep track of maximum area and the two pointers
        max_area = 0
        left = 0
        right = len(height) - 1
        
        # Move the pointers inwards until they meet
        while left < right:
            # Calculate the current area
            current_area = min(height[left], height[right]) * (right - left)
            # Update the maximum area if necessary
            max_area = max(max_area, current_area)
            # Move the smaller pointer inwards (to increase the potential area)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        
        return max_area
