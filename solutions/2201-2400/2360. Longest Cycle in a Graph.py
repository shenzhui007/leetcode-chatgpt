from typing import List

class Solution:
    def longestCycle(self, edges: List[int]) -> int:
        visited_at = [0] * len(edges)
        time = 1
        answer = -1
        for node in range(len(edges)):
            if visited_at[node]:
                continue
            start_time = time
            while node != -1 and not visited_at[node]:
                visited_at[node] = time
                time += 1
                node = edges[node]
            if node != -1 and visited_at[node] >= start_time:
                answer = max(answer, time - visited_at[node])
        return answer
