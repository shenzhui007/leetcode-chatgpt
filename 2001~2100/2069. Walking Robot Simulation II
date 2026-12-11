from typing import List

class Robot:
    def __init__(self, width: int, height: int):
        self.east_steps = width - 1
        self.north_steps = height - 1
        self.perimeter = 2 * (self.east_steps + self.north_steps)
        self.offset = 0
        self.moved = False

    def step(self, num: int) -> None:
        self.offset = (self.offset + num) % self.perimeter
        self.moved = self.moved or num > 0

    def getPos(self) -> List[int]:
        offset = self.offset
        east, north = self.east_steps, self.north_steps
        if offset <= east:
            return [offset, 0]
        offset -= east
        if offset <= north:
            return [east, offset]
        offset -= north
        if offset <= east:
            return [east - offset, north]
        return [0, north - (offset - east)]

    def getDir(self) -> str:
        offset = self.offset
        if offset == 0:
            return 'South' if self.moved else 'East'
        if offset <= self.east_steps:
            return 'East'
        if offset <= self.east_steps + self.north_steps:
            return 'North'
        if offset <= 2 * self.east_steps + self.north_steps:
            return 'West'
        return 'South'
