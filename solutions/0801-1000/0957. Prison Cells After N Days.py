from typing import List


class Solution:
    def prisonAfterNDays(self, cells: List[int], n: int) -> List[int]:
        state = tuple(cells)
        seen = {}
        history = []
        while n > len(history):
            if state in seen:
                start = seen[state]
                cycle = len(history) - start
                return list(history[start + (n - start) % cycle])
            seen[state] = len(history)
            history.append(state)
            state = (0,) + tuple(int(state[i-1] == state[i+1]) for i in range(1, 7)) + (0,)
        return list(state)
