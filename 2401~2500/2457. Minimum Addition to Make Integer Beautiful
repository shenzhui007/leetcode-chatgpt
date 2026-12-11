class Solution:
    def makeIntegerBeautiful(self, n: int, target: int) -> int:
        rounded = n
        place = 10
        while sum(map(int, str(rounded))) > target:
            rounded += (-rounded) % place
            place *= 10
        return rounded - n
