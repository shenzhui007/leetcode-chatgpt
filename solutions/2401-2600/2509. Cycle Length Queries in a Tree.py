from typing import List

class Solution:
    def cycleLengthQueries(self, n: int, queries: List[List[int]]) -> List[int]:
        answer = []
        for a, b in queries:
            length = 1
            while a != b:
                if a > b:
                    a //= 2
                else:
                    b //= 2
                length += 1
            answer.append(length)
        return answer
