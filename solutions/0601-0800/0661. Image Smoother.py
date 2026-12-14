from typing import List

class Solution:
    def imageSmoother(self, img: List[List[int]]) -> List[List[int]]:
        m, n = len(img), len(img[0])
        res = [[0] * n for _ in range(m)]
        
        for i in range(m):
            for j in range(n):
                count = 0
                total = 0
                
                for r in range(i-1, i+2):
                    for c in range(j-1, j+2):
                        if 0 <= r < m and 0 <= c < n:
                            count += 1
                            total += img[r][c]
                
                res[i][j] = total // count
                
        return res
