from collections import Counter, defaultdict


class FreqStack:
    def __init__(self):
        self.frequency = Counter()
        self.groups = defaultdict(list)
        self.maximum = 0

    def push(self, val: int) -> None:
        self.frequency[val] += 1
        freq = self.frequency[val]
        self.groups[freq].append(val)
        self.maximum = max(self.maximum, freq)

    def pop(self) -> int:
        values = self.groups[self.maximum]
        val = values.pop()
        self.frequency[val] -= 1
        if not values:
            self.maximum -= 1
        return val
