from typing import List


class Solution:
    def distributeCandies(self, candies: int, num_people: int) -> List[int]:
        result = [0]*num_people
        gift = 1
        while candies:
            actual = min(candies,gift)
            result[(gift-1)%num_people] += actual
            candies -= actual
            gift += 1
        return result
