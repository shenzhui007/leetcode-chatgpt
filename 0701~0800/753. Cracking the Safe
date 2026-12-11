class Solution:
    def crackSafe(self, n: int, k: int) -> str:
        base=k**(n-1)
        next_digit=[0]*base
        stack=[(0,'')]
        answer=[]
        while stack:
            u,d=stack[-1]
            if next_digit[u]<k:
                x=next_digit[u]
                next_digit[u]+=1
                stack.append(((u*k+x)%base,str(x)))
            else:
                stack.pop()
                answer.append(d)
        return ''.join(answer)+'0'*(n-1)
