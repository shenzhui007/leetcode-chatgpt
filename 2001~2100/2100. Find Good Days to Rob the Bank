from typing import List

class Solution:
    def goodDaysToRobBank(self, security: List[int], time: int) -> List[int]:
        length = len(security)
        decreasing = [0] * length
        for i in range(1, length):
            if security[i - 1] >= security[i]:
                decreasing[i] = decreasing[i - 1] + 1

        increasing = 0
        answer = []
        for i in range(length - 1, -1, -1):
            if i + 1 < length and security[i] <= security[i + 1]:
                increasing += 1
            else:
                increasing = 0
            if decreasing[i] >= time and increasing >= time:
                answer.append(i)
        answer.reverse()
        return answer
