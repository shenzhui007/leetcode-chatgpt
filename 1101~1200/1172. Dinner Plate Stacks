from heapq import heappush,heappop


class DinnerPlates:
    def __init__(self, capacity: int):
        self.capacity=capacity
        self.stacks=[]
        self.available=[]
        self.candidates=set()

    def offer(self,i):
        if i not in self.candidates:
            self.candidates.add(i)
            heappush(self.available,i)

    def push(self, val: int) -> None:
        while self.available and self.available[0] not in self.candidates:
            heappop(self.available)
        if self.available:
            i=heappop(self.available)
            self.candidates.remove(i)
        else:
            i=len(self.stacks)
            self.stacks.append([])
        self.stacks[i].append(val)
        if len(self.stacks[i])<self.capacity:
            self.offer(i)

    def pop(self) -> int:
        if not self.stacks:
            return -1
        return self.popAtStack(len(self.stacks)-1)

    def popAtStack(self, index: int) -> int:
        if index>=len(self.stacks) or not self.stacks[index]:
            return -1
        value=self.stacks[index].pop()
        self.offer(index)
        while self.stacks and not self.stacks[-1]:
            self.candidates.discard(len(self.stacks)-1)
            self.stacks.pop()
        return value
