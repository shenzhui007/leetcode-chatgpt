from typing import List


class Solution:
    def sampleStats(self, count: List[int]) -> List[float]:
        total = sum(count)
        minimum = next(i for i,c in enumerate(count) if c)
        maximum = next(i for i in range(255,-1,-1) if count[i])
        mean = sum(i*c for i,c in enumerate(count))/total
        mode = max(range(256),key=count.__getitem__)
        a,b = (total-1)//2,total//2
        seen = 0
        lower = upper = None
        for i,c in enumerate(count):
            seen += c
            if lower is None and seen > a:
                lower = i
            if seen > b:
                upper = i
                break
        return [minimum,maximum,mean,(lower+upper)/2,mode]
