class Solution:
    def sumGame(self, num: str) -> bool:
        mid = len(num) // 2
        difference = unknown = 0
        for i, char in enumerate(num):
            sign = 1 if i < mid else -1
            if char == '?':
                unknown += sign
            else:
                difference += sign * int(char)
        return 2 * difference + 9 * unknown != 0
