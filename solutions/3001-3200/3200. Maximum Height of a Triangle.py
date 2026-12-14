class Solution:
    def maxHeightOfTriangle(self, red: int, blue: int) -> int:
        def height(a, b):
            row = 1
            while a >= row:
                a, b = b, a - row
                row += 1
            return row - 1
        return max(height(red, blue), height(blue, red))
