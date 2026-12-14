from typing import List


class Solution:
    def assignUmbrella(self, rain: List[int]) -> List[str]:
        a = b = 0
        ans = []
        for i, wet in enumerate(rain):
            if not wet:
                ans.append("None")
            elif i + 1 < len(rain) and rain[i + 1] and a <= b:
                ans.append("Alice")
                a += 1
            else:
                ans.append("Bob")
                b += 1
        return ans
