class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        x = y = direction = 0
        steps = ((0,1), (1,0), (0,-1), (-1,0))
        for ch in instructions:
            if ch == "G":
                dx, dy = steps[direction]
                x += dx
                y += dy
            elif ch == "L":
                direction = (direction-1) % 4
            else:
                direction = (direction+1) % 4
        return (x == 0 and y == 0) or direction != 0
