from typing import List


class Solution:
    def maxProfitAssignment(self, difficulty: List[int], profit: List[int], worker: List[int]) -> int:
        jobs = sorted(zip(difficulty, profit))
        best = index = answer = 0
        for ability in sorted(worker):
            while index < len(jobs) and jobs[index][0] <= ability:
                best = max(best, jobs[index][1])
                index += 1
            answer += best
        return answer
