from collections import Counter

class Solution:
    def countLargestGroup(self, n: int) -> int:
        counts=Counter(sum(map(int,str(x))) for x in range(1,n+1))
        top=max(counts.values())
        return sum(x==top for x in counts.values())
