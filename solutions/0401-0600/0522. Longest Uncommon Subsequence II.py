from typing import List

class Solution:
    def findLUSlength(self, strs: List[str]) -> int:
        def is_subsequence(s: str, t: str) -> bool:
            """
            Returns True if s is a subsequence of t, else False.
            """
            i, j = 0, 0
            while i < len(s) and j < len(t):
                if s[i] == t[j]:
                    i += 1
                j += 1
            return i == len(s)
        
        strs.sort(key=len, reverse=True)  # sort strings by length in descending order
        
        for i, s in enumerate(strs):
            if all(not is_subsequence(s, t) for j, t in enumerate(strs) if i != j):
                return len(s)
        return -1
