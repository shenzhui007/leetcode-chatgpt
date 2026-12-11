from collections import deque

class Solution:
    def isTransformable(self, s: str, t: str) -> bool:
        positions = [deque() for _ in range(10)]
        for i, char in enumerate(s):
            positions[int(char)].append(i)

        for char in t:
            digit = int(char)
            queue = positions[digit]
            if not queue:
                return False
            index = queue.popleft()
            for smaller in range(digit):
                if positions[smaller] and positions[smaller][0] < index:
                    return False
        return True
