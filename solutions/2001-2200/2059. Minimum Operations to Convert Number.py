from typing import List
from collections import deque

class Solution:
    def minimumOperations(self, nums: List[int], start: int, goal: int) -> int:
        queue = deque([(start,0)])
        seen = {start}
        while queue:
            value,steps = queue.popleft()
            if value == goal:
                return steps
            for x in nums:
                for nxt in (value+x,value-x,value^x):
                    if nxt == goal:
                        return steps+1
                    if 0 <= nxt <= 1000 and nxt not in seen:
                        seen.add(nxt)
                        queue.append((nxt,steps+1))
        return -1
