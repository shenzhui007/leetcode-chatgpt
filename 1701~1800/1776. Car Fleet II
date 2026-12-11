from typing import List

class Solution:
    def getCollisionTimes(self, cars: List[List[int]]) -> List[float]:
        times = [-1.0] * len(cars)
        stack = []
        for i in range(len(cars) - 1, -1, -1):
            pos, speed = cars[i]
            while stack:
                j = stack[-1]
                next_pos, next_speed = cars[j]
                if speed <= next_speed:
                    stack.pop()
                    continue
                time = (next_pos - pos) / (speed - next_speed)
                if times[j] < 0 or time <= times[j]:
                    times[i] = time
                    break
                stack.pop()
            stack.append(i)
        return times
