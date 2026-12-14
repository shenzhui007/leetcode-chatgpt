from collections import Counter
from typing import List


class Solution:
    def minSetSize(self, arr: List[int]) -> int:
        removed=0
        for i,(_,count) in enumerate(Counter(arr).most_common(),1):
            removed+=count
            if removed>=len(arr)//2:
                return i
