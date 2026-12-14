from typing import List


class Solution:
    def survivedRobotsHealths(self, positions: List[int], healths: List[int],
                              directions: str) -> List[int]:
        health = healths.copy()
        right = []
        for i in sorted(range(len(positions)), key=positions.__getitem__):
            if directions[i] == "R":
                right.append(i)
                continue

            while right and health[i]:
                j = right[-1]
                if health[j] > health[i]:
                    health[j] -= 1
                    health[i] = 0
                else:
                    right.pop()
                    health[i] = health[i] - 1 if health[i] > health[j] else 0
                    health[j] = 0
        return [value for value in health if value]
