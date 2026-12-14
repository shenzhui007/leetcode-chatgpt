from typing import List


class Solution:
    def minOperations(self, nums: List[int], k: int, queries: List[List[int]]) -> List[int]:
        from itertools import accumulate
        a = [x//k for x in nums]
        prefix = list(accumulate(a, initial=0))
        run = [0]
        for i in range(1, len(a)):
            run.append(i if (nums[i]-nums[i-1])%k else run[-1])
        levels = []
        for j in reversed(range(max(a).bit_length())):
            low, high = [], []
            cnt, sums = [0], [0]
            for x in a:
                if x >> j & 1:
                    high.append(x)
                    sums.append(sums[-1])
                else:
                    low.append(x)
                    sums.append(sums[-1]+x)
                cnt.append(len(low))
            levels.append((cnt, sums, len(low)))
            a = low+high
        ans = []
        for l, r in queries:
            if run[r] > l:
                ans.append(-1)
                continue
            r += 1
            cost = prefix[r]-prefix[l]
            odd = (r-l)%2
            need = (r-l)//2
            for cnt, sums, size in levels:
                x, y = cnt[l], cnt[r]
                if y-x > need:
                    l, r = x, y
                else:
                    cost -= 2*(sums[r]-sums[l])
                    need -= y-x
                    l, r = size+l-x, size+r-y
            ans.append(cost-(2*need+odd)*a[l])
        return ans
