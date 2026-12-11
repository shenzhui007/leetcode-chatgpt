class Solution:
    def countCollisions(self, directions: str) -> int:
        left, right = 0, len(directions)
        while left < right and directions[left] == 'L':
            left += 1
        while left < right and directions[right - 1] == 'R':
            right -= 1
        return sum(directions[i] != 'S' for i in range(left, right))
