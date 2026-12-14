from collections import Counter


class FrequencyTracker:
    def __init__(self):
        self.count = Counter()
        self.by_frequency = Counter()

    def _update(self, number, change):
        old = self.count[number]
        new = old + change
        if old:
            self.by_frequency[old] -= 1
            if not self.by_frequency[old]:
                del self.by_frequency[old]
        if new:
            self.count[number] = new
            self.by_frequency[new] += 1
        else:
            del self.count[number]

    def add(self, number: int) -> None:
        self._update(number, 1)

    def deleteOne(self, number: int) -> None:
        if self.count[number]:
            self._update(number, -1)

    def hasFrequency(self, frequency: int) -> bool:
        return self.by_frequency[frequency] > 0
