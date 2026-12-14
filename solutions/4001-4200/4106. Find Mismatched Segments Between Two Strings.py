from typing import List


class Solution:
    def findMismatchedSegments(self, s1: str, s2: str) -> List[List[str]]:
        start = 0
        ans = []
        for i in range(len(s1) + 1):
            if i == len(s1) or s1[i] == s2[i]:
                if start < i:
                    ans.append([s1[start:i], s2[start:i]])
                start = i + 1
        return ans
