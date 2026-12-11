from typing import List


class Solution:
    def canMakePaliQueries(self, s: str, queries: List[List[int]]) -> List[bool]:
        prefix=[0]
        for ch in s:
            prefix.append(prefix[-1]^(1<<(ord(ch)-97)))
        return [(prefix[right+1]^prefix[left]).bit_count()//2<=k
                for left,right,k in queries]
