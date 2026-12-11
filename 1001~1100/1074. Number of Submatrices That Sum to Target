from collections import defaultdict
from typing import List


class Solution:
    def numSubmatrixSumTarget(self, matrix: List[List[int]], target: int) -> int:
        if len(matrix) > len(matrix[0]):
            matrix = list(zip(*matrix))
        m,n = len(matrix),len(matrix[0])
        answer = 0
        for top in range(m):
            sums = [0]*n
            for bottom in range(top,m):
                count = defaultdict(int)
                count[0] = 1
                prefix = 0
                for j,value in enumerate(matrix[bottom]):
                    sums[j] += value
                    prefix += sums[j]
                    answer += count.get(prefix-target,0)
                    count[prefix] += 1
        return answer
