class Allocator:
    def __init__(self, n: int):
        self.slots = [0] * n

    def allocate(self, size: int, mID: int) -> int:
        free = 0
        for end, owner in enumerate(self.slots):
            free = 0 if owner else free + 1
            if free == size:
                start = end + 1 - size
                self.slots[start:end + 1] = [mID] * size
                return start
        return -1

    def freeMemory(self, mID: int) -> int:
        released = 0
        for i, owner in enumerate(self.slots):
            if owner == mID:
                self.slots[i] = 0
                released += 1
        return released
