from typing import List


class Solution:
    def numOfBurgers(self, tomatoSlices: int, cheeseSlices: int) -> List[int]:
        extra=tomatoSlices-2*cheeseSlices
        if extra<0 or extra%2 or extra>2*cheeseSlices:
            return []
        jumbo=extra//2
        return [jumbo,cheeseSlices-jumbo]
