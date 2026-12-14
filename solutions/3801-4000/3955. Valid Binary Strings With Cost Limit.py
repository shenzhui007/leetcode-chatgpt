from typing import List


class Solution:
    def generateValidStrings(self, n: int, k: int) -> List[str]:
        ans = []

        def visit(s, left):
            i = len(s)
            if i == n:
                ans.append(s)
                return
            visit(s+"0", left)
            if i <= left and not s.endswith("1"):
                visit(s+"1", left-i)

        visit("", k)
        return ans
