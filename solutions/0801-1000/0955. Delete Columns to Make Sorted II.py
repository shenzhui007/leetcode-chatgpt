from typing import List


class Solution:
    def minDeletionSize(self, strs: List[str]) -> int:
        resolved = [False] * (len(strs) - 1)
        deleted = 0
        for col in range(len(strs[0])):
            if any(not resolved[i] and strs[i][col] > strs[i + 1][col]
                   for i in range(len(resolved))):
                deleted += 1
                continue
            for i in range(len(resolved)):
                if strs[i][col] < strs[i + 1][col]:
                    resolved[i] = True
        return deleted
