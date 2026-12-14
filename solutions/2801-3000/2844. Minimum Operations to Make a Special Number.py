class Solution:
    def minimumOperations(self, num: str) -> int:
        n = len(num)
        best = n - int('0' in num)
        for a, b in ('00', '25', '50', '75'):
            last = num.rfind(b)
            if last > 0:
                first = num.rfind(a, 0, last)
                if first >= 0:
                    best = min(best, n - first - 2)
        return best
