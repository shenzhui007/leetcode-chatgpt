from collections import defaultdict
from typing import List


class Solution:
    def groupThePeople(self, groupSizes: List[int]) -> List[List[int]]:
        pending=defaultdict(list)
        result=[]
        for i,size in enumerate(groupSizes):
            pending[size].append(i)
            if len(pending[size])==size:
                result.append(pending.pop(size))
        return result
