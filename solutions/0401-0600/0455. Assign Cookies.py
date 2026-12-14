from typing import List

class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        g.sort() # sort the children's greed factors
        s.sort() # sort the cookie sizes
        i = j = count = 0
        while i < len(g) and j < len(s):
            if s[j] >= g[i]: # if we can assign the cookie j to child i
                count += 1
                i += 1
            j += 1
        return count
