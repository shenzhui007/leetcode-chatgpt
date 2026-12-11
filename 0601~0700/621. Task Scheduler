from collections import Counter
from typing import List

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        task_counts = Counter(tasks)
        max_count = max(task_counts.values())
        num_max_count = sum(1 for count in task_counts.values() if count == max_count)
        return max(len(tasks), (max_count - 1) * (n + 1) + num_max_count)
