from typing import List


class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        i = j = 0
        answer = []
        while i < len(firstList) and j < len(secondList):
            a, b = firstList[i]
            c, d = secondList[j]
            left, right = max(a, c), min(b, d)
            if left <= right:
                answer.append([left, right])
            if b < d:
                i += 1
            else:
                j += 1
        return answer
