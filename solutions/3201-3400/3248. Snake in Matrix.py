from typing import List


class Solution:
    def finalPositionOfSnake(self, n: int, commands: List[str]) -> int:
        step = {"UP": -n, "DOWN": n, "LEFT": -1, "RIGHT": 1}
        return sum(step[c] for c in commands)
