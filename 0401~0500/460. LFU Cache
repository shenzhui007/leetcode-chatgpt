from collections import OrderedDict, defaultdict


class LFUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.frequency = {}
        self.groups = defaultdict(OrderedDict)
        self.minimum = 0

    def _promote(self, key, value):
        count = self.frequency[key]
        group = self.groups[count]
        del group[key]
        if not group:
            del self.groups[count]
            if self.minimum == count:
                self.minimum += 1
        self.frequency[key] = count + 1
        self.groups[count + 1][key] = value

    def get(self, key: int) -> int:
        if key not in self.frequency:
            return -1
        value = self.groups[self.frequency[key]][key]
        self._promote(key, value)
        return value

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return
        if key in self.frequency:
            self._promote(key, value)
            return
        if len(self.frequency) == self.capacity:
            # Each group keeps its least recently used entry at the front.
            group = self.groups[self.minimum]
            oldest, _ = group.popitem(last=False)
            del self.frequency[oldest]
            if not group:
                del self.groups[self.minimum]
        self.minimum = 1
        self.frequency[key] = 1
        self.groups[1][key] = value
