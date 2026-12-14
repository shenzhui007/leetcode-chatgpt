from typing import List


class Solution:
    def minJumps(self, nums: List[int]) -> int:
        from collections import defaultdict
        from math import isqrt
        top = max(nums)
        prime = bytearray([1])*(top+1)
        prime[:2] = bytes(2)
        for p in range(2, isqrt(top)+1):
            if prime[p]:
                prime[p*p::p] = bytes((top-p*p)//p+1)
        pos = defaultdict(list)
        for i, x in enumerate(nums):
            pos[x].append(i)
        q = [0]
        d = [-1]*len(nums)
        d[0] = 0
        for i in q:
            if i == len(nums)-1:
                return d[i]
            nxt = [i-1, i+1]
            p = nums[i]
            if prime[p]:
                prime[p] = 0
                for x in range(p, top+1, p):
                    nxt.extend(pos.pop(x, []))
            for j in nxt:
                if 0 <= j < len(nums) and d[j] == -1:
                    d[j] = d[i]+1
                    q.append(j)
        return d[-1]
