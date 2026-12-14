from collections import Counter

class Solution:
    def sortString(self, s: str) -> str:
        c=Counter(s)
        ans=[]
        keys=sorted(c)
        while len(ans)<len(s):
            for order in (keys,reversed(keys)):
                for k in order:
                    if c[k]:
                        c[k]-=1
                        ans.append(k)
        return ''.join(ans)
