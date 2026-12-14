class Solution:
    def minOperations(self, s: str) -> int:
        best = 13 * len(s)
        for shift in range(len(s)):
            if shift >= best:
                break
            cost = shift
            for i in range(len(s) // 2):
                d = abs(ord(s[i]) - ord(s[-1 - i]))
                cost += min(d, 26 - d)
                if cost >= best:
                    break
            best = min(best, cost)
            s = s[1:] + s[0]
        return best
