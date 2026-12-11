from collections import Counter
from typing import List


class Solution:
    def maxEqualFreq(self, nums: List[int]) -> int:
        count=Counter()
        frequencies=Counter()
        largest=answer=0
        for length,value in enumerate(nums,1):
            old=count[value]
            if old:
                frequencies[old]-=1
            count[value]+=1
            new=count[value]
            frequencies[new]+=1
            largest=max(largest,new)
            if (largest==1
                    or frequencies[largest]==1 and largest+(largest-1)*frequencies[largest-1]==length
                    or frequencies[1]==1 and largest*frequencies[largest]+1==length):
                answer=length
        return answer
