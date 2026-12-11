from typing import List
from collections import Counter, defaultdict

class DetectSquares:
    def __init__(self):
        self.columns = defaultdict(Counter)

    def add(self, point: List[int]) -> None:
        x,y = point
        self.columns[x][y] += 1

    def count(self, point: List[int]) -> int:
        x,y = point
        result = 0
        for yy,count in self.columns.get(x,{}).items():
            if yy == y:
                continue
            distance = yy-y
            for xx in (x-distance,x+distance):
                column = self.columns.get(xx,{})
                result += count*column.get(y,0)*column.get(yy,0)
        return result
