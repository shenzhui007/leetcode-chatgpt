from typing import List

class Solution:
    def checkDistances(self, s: str, distance: List[int]) -> bool:
        first = {}
        for i, char in enumerate(s):
            if char in first:
                if i - first[char] - 1 != distance[ord(char) - ord('a')]:
                    return False
            else:
                first[char] = i
        return True
