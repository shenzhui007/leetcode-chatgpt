from typing import List


class Solution:
    def countSuffix(self, nums: List[int], target: List[int]) -> List[int]:
        from collections import Counter
        n = len(nums)
        data = nums + [0] + target
        z = [0] * len(data)
        l = r = 0
        for i in range(1, len(data)):
            if i < r:
                z[i] = min(r - i, z[i - l])
            while i + z[i] < len(data) and data[z[i]] == data[i + z[i]]:
                z[i] += 1
            if i + z[i] > r:
                l, r = i, i + z[i]
        diff = Counter(nums)
        low = 0
        ans = []
        for j, x in enumerate(target):
            if j and target[j - 1] < x:
                low = j
            diff[x] -= 1
            if not diff[x]:
                del diff[x]
            if j >= n:
                y = target[j - n]
                diff[y] += 1
                if not diff[y]:
                    del diff[y]
            start = j - n + 1
            if start >= 0:
                high = min(j, start + z[n + 1 + start])
                ans.append(0 if diff else max(0, high - max(start, low) + 1))
        return ans
