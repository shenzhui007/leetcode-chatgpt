from typing import List


class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int,
                     queries: List[int]) -> List[int]:
        logs = sorted(logs, key=lambda entry: entry[1])
        answer = [0] * len(queries)
        counts = [0] * (n + 1)
        left = right = active = 0
        for i in sorted(range(len(queries)), key=queries.__getitem__):
            end = queries[i]
            while right < len(logs) and logs[right][1] <= end:
                server = logs[right][0]
                counts[server] += 1
                if counts[server] == 1:
                    active += 1
                right += 1
            while left < right and logs[left][1] < end - x:
                server = logs[left][0]
                counts[server] -= 1
                if counts[server] == 0:
                    active -= 1
                left += 1
            answer[i] = n - active
        return answer
