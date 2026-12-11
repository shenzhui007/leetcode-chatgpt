from collections import defaultdict


class TimeMap:
    def __init__(self):
        self.values = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.values[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        entries = self.values.get(key, [])
        left, right = 0, len(entries)
        while left < right:
            mid = (left + right) // 2
            if entries[mid][0] <= timestamp:
                left = mid + 1
            else:
                right = mid
        return entries[left - 1][1] if left else ""
