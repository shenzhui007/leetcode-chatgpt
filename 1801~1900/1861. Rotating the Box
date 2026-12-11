from typing import List

class Solution:
    def rotateTheBox(self, box: List[List[str]]) -> List[List[str]]:
        m, n = len(box), len(box[0])
        result = [['.'] * m for _ in range(n)]
        for r, row in enumerate(box):
            dest = n - 1
            for c in range(n - 1, -1, -1):
                if row[c] == '*':
                    result[c][m - 1 - r] = '*'
                    dest = c - 1
                elif row[c] == '#':
                    result[dest][m - 1 - r] = '#'
                    dest -= 1
        return result
