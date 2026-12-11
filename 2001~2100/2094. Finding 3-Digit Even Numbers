from collections import Counter
from typing import List

class Solution:
    def findEvenNumbers(self, digits: List[int]) -> List[int]:
        available = Counter(digits)
        answer = []
        for value in range(100, 1000, 2):
            needed = Counter((value // 100, value // 10 % 10, value % 10))
            if all(available[digit] >= count for digit, count in needed.items()):
                answer.append(value)
        return answer
