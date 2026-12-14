class Solution:
    def hasSameDigits(self, s: str) -> bool:
        row = list(map(int, s))
        while len(row) > 2:
            row = [(a+b)%10 for a, b in zip(row, row[1:])]
        return row[0] == row[1]
