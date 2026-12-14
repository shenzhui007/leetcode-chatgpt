from typing import List


class Solution:
    def partitionString(self, s: str) -> List[str]:
        root = {}
        node = root
        ans = []
        start = 0
        for i, c in enumerate(s):
            if c in node:
                node = node[c]
            else:
                node[c] = {}
                ans.append(s[start:i+1])
                start = i+1
                node = root
        return ans
