from typing import List


class Solution:
    def minProcessingTime(self, processorTime: List[int], tasks: List[int]) -> int:
        starts = sorted(processorTime)
        durations = sorted(tasks, reverse=True)
        return max(start + durations[4 * i] for i, start in enumerate(starts))
