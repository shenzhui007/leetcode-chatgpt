class Solution:
    def isValid(self, code: str) -> bool:
        stack=[]
        i=0
        while i<len(code):
            if i and not stack:
                return False
            if code.startswith("<![CDATA[",i):
                if not stack:
                    return False
                end=code.find("]]>",i+9)
                if end<0:
                    return False
                i=end+3
            elif code.startswith("</",i):
                end=code.find(">",i+2)
                if end<0 or not stack or code[i+2:end]!=stack.pop():
                    return False
                i=end+1
            elif code[i]=="<":
                end=code.find(">",i+1)
                if end<0:
                    return False
                name=code[i+1:end]
                if not 1<=len(name)<=9 or any(not "A"<=ch<="Z" for ch in name):
                    return False
                stack.append(name)
                i=end+1
            else:
                if not stack:
                    return False
                i+=1
        return not stack and bool(code)
