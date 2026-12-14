from typing import List


class Solution:
    def elevatorRequests(self, n: int, start: int, requests: List[int]) -> int:
        left = [start] + sorted((x for x in requests if x < start), reverse=True)
        right = [start] + sorted(x for x in requests if x > start)
        m = len(right)
        a = [10**18] * m
        b = a.copy()
        a[0] = b[0] = 0
        for i, x in enumerate(left):
            for j, y in enumerate(right):
                rem = len(left) + m - 1 - i - j
                if i:
                    a[j] = min(a[j] + (left[i - 1] - x) * rem, b[j] + (y - x) * rem)
                if j:
                    b[j] = min(a[j - 1] + (y - x) * rem, b[j - 1] + (y - right[j - 1]) * rem)
                elif i:
                    b[j] = 10**18
        return min(a[-1], b[-1])
