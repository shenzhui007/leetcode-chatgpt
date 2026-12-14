class Solution:
    def tilingRectangle(self, n: int, m: int) -> int:
        if n<m:
            n,m=m,n
        if n==m:
            return 1
        skyline=[0]*m
        best=n*m
        seen={}

        def visit(used):
            nonlocal best
            if used>=best:
                return
            height=min(skyline)
            if height==n:
                best=used
                return
            normal=tuple(skyline)
            key=min(normal,normal[::-1])
            if seen.get(key,best)<=used:
                return
            seen[key]=used
            i=skyline.index(height)
            j=i
            while j<m and skyline[j]==height:
                j+=1
            width=min(j-i,n-height)
            for side in range(width,0,-1):
                for k in range(i,i+side):
                    skyline[k]+=side
                visit(used+1)
                for k in range(i,i+side):
                    skyline[k]-=side

        visit(0)
        return best
