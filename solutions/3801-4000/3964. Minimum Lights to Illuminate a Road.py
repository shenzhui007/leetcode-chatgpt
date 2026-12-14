from typing import List


class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        reach = [-1]*n
        for i, v in enumerate(lights):
            if v:
                a = max(0, i-v)
                reach[a] = max(reach[a], i+v)
        end, ans = -1, 0
        for i, r in enumerate(reach):
            end = max(end, r)
            if end < i:
                ans += 1
                end = i+2
        return ans
