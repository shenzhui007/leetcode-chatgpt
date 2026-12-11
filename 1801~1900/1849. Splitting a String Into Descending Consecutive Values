class Solution:
    def splitString(self, s: str) -> bool:
        n = len(s)

        def match(index, target):
            if index == n:
                return True
            if target < 0:
                return False
            value = 0
            for end in range(index, n):
                value = value * 10 + int(s[end])
                if value > target:
                    return False
                if value == target and match(end + 1, target - 1):
                    return True
            return False

        first = 0
        for end in range(n - 1):
            first = first * 10 + int(s[end])
            if match(end + 1, first - 1):
                return True
        return False
