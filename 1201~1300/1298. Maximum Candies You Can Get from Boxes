from collections import deque
from typing import List


class Solution:
    def maxCandies(self, status: List[int], candies: List[int], keys: List[List[int]], containedBoxes: List[List[int]], initialBoxes: List[int]) -> int:
        owned=set(initialBoxes)
        openable={i for i,value in enumerate(status) if value}
        opened=set()
        queue=deque(owned&openable)
        result=0
        while queue:
            box=queue.popleft()
            if box in opened:
                continue
            opened.add(box)
            result+=candies[box]
            for key in keys[box]:
                if key not in openable:
                    openable.add(key)
                    if key in owned:
                        queue.append(key)
            for child in containedBoxes[box]:
                if child not in owned:
                    owned.add(child)
                    if child in openable:
                        queue.append(child)
        return result
