from typing import List


class TaskManager:
    def __init__(self, tasks: List[List[int]]):
        self.live = {}
        self.heap = []
        for user, task, priority in tasks:
            self.add(user, task, priority)

    def add(self, userId: int, taskId: int, priority: int) -> None:
        from heapq import heappush
        self.live[taskId] = (userId, priority)
        heappush(self.heap, (-priority, -taskId))

    def edit(self, taskId: int, newPriority: int) -> None:
        self.add(self.live[taskId][0], taskId, newPriority)

    def rmv(self, taskId: int) -> None:
        del self.live[taskId]

    def execTop(self) -> int:
        from heapq import heappop
        while self.heap:
            p, t = heappop(self.heap)
            if -t in self.live and self.live[-t][1] == -p:
                return self.live.pop(-t)[0]
        return -1
