from typing import List


class Solution:
    def countOfPeaks(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        n = len(nums)
        peaks = [0] * n
        tree = [0] * n

        def refresh(i):
            if 0 < i < n - 1:
                p = nums[i - 1] < nums[i] > nums[i + 1]
                delta = p - peaks[i]
                peaks[i] = p
                while i < n and delta:
                    tree[i] += delta
                    i += i & -i

        def prefix(i):
            total = 0
            while i > 0:
                total += tree[i]
                i -= i & -i
            return total

        for i in range(1, n - 1):
            refresh(i)
        answer = []
        for kind, a, b in queries:
            if kind == 1:
                answer.append(prefix(b - 1) - prefix(a) if b > a else 0)
            else:
                nums[a] = b
                for i in range(a - 1, a + 2):
                    refresh(i)
        return answer
