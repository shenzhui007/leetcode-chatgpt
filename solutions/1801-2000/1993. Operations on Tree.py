from typing import List

class LockingTree:
    def __init__(self, parent: List[int]):
        self.parent = parent
        self.owner = [0]*len(parent)
        self.children = [[] for _ in parent]
        for i in range(1,len(parent)):
            self.children[parent[i]].append(i)

    def lock(self, num: int, user: int) -> bool:
        if self.owner[num]:
            return False
        self.owner[num] = user
        return True

    def unlock(self, num: int, user: int) -> bool:
        if self.owner[num] != user:
            return False
        self.owner[num] = 0
        return True

    def upgrade(self, num: int, user: int) -> bool:
        node = num
        while node != -1:
            if self.owner[node]:
                return False
            node = self.parent[node]
        stack = list(self.children[num])
        found = False
        while stack:
            node = stack.pop()
            if self.owner[node]:
                self.owner[node] = 0
                found = True
            stack.extend(self.children[node])
        if found:
            self.owner[num] = user
        return found
