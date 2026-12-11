from typing import List


class Solution:
    def numMovesStones(self, a: int, b: int, c: int) -> List[int]:
        a, b, c = sorted((a, b, c))
        maximum = c-a-2
        if maximum == 0:
            minimum = 0
        elif min(b-a, c-b) <= 2:
            minimum = 1
        else:
            minimum = 2
        return [minimum, maximum]
