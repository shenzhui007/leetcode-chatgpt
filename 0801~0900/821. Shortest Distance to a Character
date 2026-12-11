from typing import List


class Solution:
    def shortestToChar(self, s: str, c: str) -> List[int]:
        n = len(s)
        answer = [n] * n
        previous = -n
        for i, char in enumerate(s):
            if char == c:
                previous = i
            answer[i] = i - previous

        following = 2 * n
        for i in range(n - 1, -1, -1):
            if s[i] == c:
                following = i
            answer[i] = min(answer[i], following - i)
        return answer
