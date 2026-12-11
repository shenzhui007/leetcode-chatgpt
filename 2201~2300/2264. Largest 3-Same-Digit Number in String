class Solution:
    def largestGoodInteger(self, num: str) -> str:
        best = ''
        for i in range(2, len(num)):
            if num[i] == num[i - 1] == num[i - 2]:
                best = max(best, num[i])
        return best * 3
