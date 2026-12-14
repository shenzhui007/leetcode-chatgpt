from typing import List


class Solution:
    def resultGrid(self, image: List[List[int]], threshold: int) -> List[List[int]]:
        m, n = len(image), len(image[0])
        result = [[0] * n for _ in range(m)]
        counts = [[0] * n for _ in range(m)]

        def region_average(i, j):
            total = 0
            for r in range(i, i + 3):
                for c in range(j, j + 3):
                    value = image[r][c]
                    if r > i and abs(value - image[r - 1][c]) > threshold:
                        return None
                    if c > j and abs(value - image[r][c - 1]) > threshold:
                        return None
                    total += value
            return total // 9

        for i in range(m - 2):
            for j in range(n - 2):
                avg = region_average(i, j)
                if avg is None:
                    continue
                for r in range(i, i + 3):
                    for c in range(j, j + 3):
                        result[r][c] += avg
                        counts[r][c] += 1

        for i in range(m):
            for j in range(n):
                count = counts[i][j]
                result[i][j] = result[i][j] // count if count else image[i][j]
        return result
