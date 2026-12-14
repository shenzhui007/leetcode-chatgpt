class Solution:
    def minimumSum(self, num: int) -> int:
        first, second, third, fourth = sorted(map(int, str(num)))
        return 10 * (first + second) + third + fourth
