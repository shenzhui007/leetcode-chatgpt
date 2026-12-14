from collections import deque
from typing import List

class Solution:
    def minimumJumps(self, forbidden: List[int], a: int, b: int, x: int) -> int:
        blocked = set(forbidden)
        limit = max(max(forbidden, default=0), x) + a + b
        queue = deque([(0, False, 0)])
        seen = {(0, False)}
        while queue:
            position, backward, steps = queue.popleft()
            if position == x:
                return steps
            for next_position, next_backward in ((position + a, False), (position - b, True)):
                if backward and next_backward:
                    continue
                state = (next_position, next_backward)
                if 0 <= next_position <= limit and next_position not in blocked and state not in seen:
                    seen.add(state)
                    queue.append((next_position, next_backward, steps + 1))
        return -1
