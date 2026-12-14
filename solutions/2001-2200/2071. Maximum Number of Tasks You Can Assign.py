from collections import deque
from typing import List

class Solution:
    def maxTaskAssign(self, tasks: List[int], workers: List[int], pills: int, strength: int) -> int:
        tasks.sort()
        workers.sort()

        def feasible(count):
            available = deque()
            worker_index = len(workers) - 1
            first_worker = len(workers) - count
            remaining_pills = pills
            for task_index in range(count - 1, -1, -1):
                task = tasks[task_index]
                while worker_index >= first_worker and workers[worker_index] + strength >= task:
                    available.append(workers[worker_index])
                    worker_index -= 1
                if not available:
                    return False
                if available[0] >= task:
                    available.popleft()
                elif remaining_pills:
                    available.pop()
                    remaining_pills -= 1
                else:
                    return False
            return True

        low, high = 0, min(len(tasks), len(workers))
        while low < high:
            middle = (low + high + 1) // 2
            if feasible(middle):
                low = middle
            else:
                high = middle - 1
        return low
