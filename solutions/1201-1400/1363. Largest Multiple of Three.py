from typing import List

class Solution:
    def largestMultipleOfThree(self, digits: List[int]) -> str:
        counts=[0]*10
        for x in digits:
            counts[x]+=1
        r=sum(digits)%3
        if r:
            def drop(rem,k):
                take=[]
                for x in range(rem,10,3):
                    take.extend([x]*min(counts[x],k-len(take)))
                    if len(take)==k:
                        for v in take:
                            counts[v]-=1
                        return True
                return False
            if not drop(r,1) and not drop(3-r,2):
                return ''
        result=''.join(str(x)*counts[x] for x in range(9,-1,-1))
        return '0' if result and result[0]=='0' else result
