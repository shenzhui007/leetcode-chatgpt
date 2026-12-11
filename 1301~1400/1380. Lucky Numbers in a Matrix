from typing import List

class Solution:
    def luckyNumbers(self, matrix: List[List[int]]) -> List[int]:
        return list(set(map(min,matrix)) & set(map(max,zip(*matrix))))
