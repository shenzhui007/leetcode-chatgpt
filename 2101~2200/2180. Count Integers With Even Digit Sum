class Solution:
    def countEven(self, num: int) -> int:
        parity = sum(map(int, str(num))) % 2
        return num // 2 - (parity if num % 2 == 0 else 0)
