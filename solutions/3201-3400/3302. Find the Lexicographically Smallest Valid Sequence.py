from typing import List


class Solution:
    def validSequence(self, word1: str, word2: str) -> List[int]:
        m = len(word2)
        latest = [-1] * m
        j = m - 1
        for i in range(len(word1) - 1, -1, -1):
            if word1[i] == word2[j]:
                latest[j] = i
                j -= 1
                if j < 0:
                    break
        answer = []
        free = True
        for i, c in enumerate(word1):
            j = len(answer)
            if c != word2[j]:
                if not free or (j + 1 < m and latest[j + 1] <= i):
                    continue
                free = False
            answer.append(i)
            if len(answer) == m:
                return answer
        return []
