class Solution:
    def alphabetBoardPath(self, target: str) -> str:
        r=c=0
        result=[]
        for ch in target:
            x,y = divmod(ord(ch)-97,5)
            result.extend(("U"*max(0,r-x),"L"*max(0,c-y),
                           "D"*max(0,x-r),"R"*max(0,y-c),"!"))
            r,c=x,y
        return "".join(result)
