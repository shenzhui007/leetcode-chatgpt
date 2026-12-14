from typing import List


class Solution:
    def resultArray(self, nums: List[int]) -> List[int]:
        rank = {x: i for i, x in enumerate(sorted(set(nums), reverse=True), 1)}
        tree = [0] * (len(rank) + 1)

        def update(i, delta):
            while i < len(tree):
                tree[i] += delta
                i += i & -i

        left, right = [nums[0]], [nums[1]]
        update(rank[nums[0]], 1)
        update(rank[nums[1]], -1)
        for x in nums[2:]:
            # Descending ranks put strictly larger values before x.
            i = rank[x] - 1
            difference = 0
            while i:
                difference += tree[i]
                i -= i & -i
            if difference > 0 or (difference == 0 and len(left) <= len(right)):
                left.append(x)
                update(rank[x], 1)
            else:
                right.append(x)
                update(rank[x], -1)
        return left + right
