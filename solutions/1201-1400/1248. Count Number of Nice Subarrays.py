from collections import Counter
from typing import List


class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        count=Counter({0:1})
        prefix=answer=0
        for value in nums:
            prefix+=value%2
            answer+=count[prefix-k]
            count[prefix]+=1
        return answer
