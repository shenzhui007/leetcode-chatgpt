class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        stack=[]
        result=list(s)
        for i,ch in enumerate(s):
            if ch=="(":
                stack.append(i)
            elif ch==")":
                if stack:
                    stack.pop()
                else:
                    result[i]=""
        for i in stack:
            result[i]=""
        return "".join(result)
