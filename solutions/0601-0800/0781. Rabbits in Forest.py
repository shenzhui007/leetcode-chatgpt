from typing import List

class Solution:
    def numRabbits(self, answers: List[int]) -> int:
        count = {}
        
        # Count the number of rabbits with each color
        for ans in answers:
            if ans in count:
                count[ans] += 1
            else:
                count[ans] = 1
        
        # Calculate the minimum number of rabbits
        total = 0
        for color, cnt in count.items():
            # Each group of (color + 1) rabbits can have the same color
            total += (cnt + color) // (color + 1) * (color + 1)
        
        return total
