class Solution:
    def maximumGap(self, skill: str, station: str) -> int:
        early = []
        j = -1
        for c in skill:
            j = station.index(c, j + 1)
            early.append(j)
        ans = 0
        j = len(station)
        for i in range(len(skill) - 1, 0, -1):
            j = station.rindex(skill[i], 0, j)
            ans = max(ans, j - early[i - 1])
        return ans
