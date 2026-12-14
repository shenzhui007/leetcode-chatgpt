class Solution:
    def minimumNumbers(self, num: int, k: int) -> int:
        if num == 0:
            return 0
        minimum = k or 10
        for count in range(1, 11):
            if count * minimum <= num and count * k % 10 == num % 10:
                return count
        return -1
