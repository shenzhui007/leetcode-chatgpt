from typing import List


class Solution:
    def countOfPeaks(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        n = len(nums)
        size = 1 << n.bit_length()
        empty = (0, 0, 0, 0)
        tree = [empty] * (2 * size)

        def merge(a, b):
            x, l, r, s = a
            y, p, q, t = b
            return (x + y, l + (l == x) * p, q + (q == y) * r, s + t + r * p)

        def leaf(i):
            if nums[i - 1] < nums[i] > nums[i + 1]:
                return (1, 0, 0, 0)
            return (1, 1, 1, 1)

        for i in range(1, n - 1):
            tree[size + i] = leaf(i)
        for i in range(size - 1, 0, -1):
            tree[i] = merge(tree[2 * i], tree[2 * i + 1])
        ans = []
        for op, a, b in queries:
            if op == 2:
                nums[a] = b
                for i in range(max(1, a - 1), min(n - 1, a + 2)):
                    j = size + i
                    tree[j] = leaf(i)
                    while j > 1:
                        j //= 2
                        tree[j] = merge(tree[2 * j], tree[2 * j + 1])
            else:
                l, r = size + a + 1, size + b
                left = right = empty
                while l < r:
                    if l & 1:
                        left = merge(left, tree[l])
                        l += 1
                    if r & 1:
                        r -= 1
                        right = merge(tree[r], right)
                    l //= 2
                    r //= 2
                length, _, _, free = merge(left, right)
                ans.append(length * (length + 1) // 2 - free)
        return ans
