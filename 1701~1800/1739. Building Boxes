class Solution:
    def minimumBoxes(self, n: int) -> int:
        height = floor = total = 0
        while total + floor + height + 1 <= n:
            height += 1
            floor += height
            total += floor
        extra = 0
        while total < n:
            extra += 1
            total += extra
        return floor + extra
