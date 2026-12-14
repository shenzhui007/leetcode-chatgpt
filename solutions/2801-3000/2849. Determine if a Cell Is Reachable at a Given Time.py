class Solution:
    def isReachableAtTime(self, sx: int, sy: int, fx: int, fy: int, t: int) -> bool:
        distance = max(abs(fx - sx), abs(fy - sy))
        if distance == 0:
            return t != 1
        return distance <= t
