from typing import List


class Solution:
    def numsSameConsecDiff(self, n: int, k: int) -> List[int]:
        numbers = list(range(1, 10))
        for _ in range(n - 1):
            nxt = []
            for number in numbers:
                last = number % 10
                for digit in {last - k, last + k}:
                    if 0 <= digit <= 9:
                        nxt.append(10 * number + digit)
            numbers = nxt
        return numbers
