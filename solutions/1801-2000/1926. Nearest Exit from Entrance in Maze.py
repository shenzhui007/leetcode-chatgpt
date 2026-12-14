from collections import deque
from typing import List

class Solution:
    def nearestExit(self, maze: List[List[str]], entrance: List[int]) -> int:
        rows, cols = len(maze), len(maze[0])
        r, c = entrance
        queue = deque([(r,c,0)])
        maze[r][c] = '+'
        while queue:
            x,y,distance = queue.popleft()
            if distance and (x == 0 or x == rows-1 or y == 0 or y == cols-1):
                return distance
            for a,b in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                if 0 <= a < rows and 0 <= b < cols and maze[a][b] == '.':
                    maze[a][b] = '+'
                    queue.append((a,b,distance+1))
        return -1
