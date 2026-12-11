from typing import List

class Solution:
    def kthPalindrome(self, queries: List[int], intLength: int) -> List[int]:
        start = 10 ** ((intLength - 1) // 2)
        answer = []
        for rank in queries:
            half = start + rank - 1
            if half >= 10 * start:
                answer.append(-1)
                continue
            prefix = str(half)
            suffix = prefix[:-1] if intLength % 2 else prefix
            answer.append(int(prefix + suffix[::-1]))
        return answer
