class Solution:
    def getLucky(self, s: str, k: int) -> int:
        total = 0
        for char in s:
            value = ord(char) - 96
            total += value // 10 + value % 10
        for _ in range(k-1):
            total = sum(map(int,str(total)))
        return total
