from collections import defaultdict
from typing import List


class Solution:
    def findHighAccessEmployees(self, access_times: List[List[str]]) -> List[str]:
        visits = defaultdict(list)
        for name, time in access_times:
            visits[name].append(int(time[:2]) * 60 + int(time[2:]))

        answer = []
        for name, times in visits.items():
            times.sort()
            if any(times[i] - times[i - 2] < 60 for i in range(2, len(times))):
                answer.append(name)
        return answer
