class Solution:
    def reverseParentheses(self, s: str) -> str:
        pairs=[0]*len(s)
        stack=[]
        for i,ch in enumerate(s):
            if ch=="(":
                stack.append(i)
            elif ch==")":
                j=stack.pop()
                pairs[i],pairs[j]=j,i
        result=[]
        i,direction=0,1
        while 0<=i<len(s):
            if s[i] in "()":
                i=pairs[i]
                direction=-direction
            else:
                result.append(s[i])
            i+=direction
        return "".join(result)
