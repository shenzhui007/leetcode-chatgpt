from typing import List


class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        if not image or image[sr][sc] == color:
            return image

        rows, cols = len(image), len(image[0])
        original = image[sr][sc]
        stack = [(sr, sc)]
        image[sr][sc] = color
        while stack:
            row, col = stack.pop()
            for r, c in ((row + 1, col), (row - 1, col), (row, col + 1), (row, col - 1)):
                if 0 <= r < rows and 0 <= c < cols and image[r][c] == original:
                    image[r][c] = color
                    stack.append((r, c))
        return image
