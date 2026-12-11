class Solution:
    def canTransform(self, start: str, result: str) -> bool:
        s=[(c,i) for i,c in enumerate(start) if c!='X']
        t=[(c,i) for i,c in enumerate(result) if c!='X']
        if len(s)!=len(t):
            return False
        for (a,i),(b,j) in zip(s,t):
            if a!=b or (a=='L' and i<j) or (a=='R' and i>j):
                return False
        return True
