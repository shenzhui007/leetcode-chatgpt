from collections import defaultdict
from typing import List

class Solution:
    def alertNames(self, keyName: List[str], keyTime: List[str]) -> List[str]:
        times = defaultdict(list)
        for name, time in zip(keyName, keyTime):
            hour, minute = map(int, time.split(':'))
            times[name].append(hour * 60 + minute)

        result = []
        for name, events in times.items():
            events.sort()
            if any(events[i] - events[i - 2] <= 60 for i in range(2, len(events))):
                result.append(name)
        return sorted(result)
