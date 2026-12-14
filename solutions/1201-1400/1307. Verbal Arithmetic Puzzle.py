from typing import List


class Solution:
    def isSolvable(self, words: List[str], result: str) -> bool:
        n=len(result)
        if max(map(len,words))>n:
            return False
        leading={word[0] for word in words+[result] if len(word)>1}
        words=[word[::-1] for word in words]
        result=result[::-1]
        assigned={}
        used=set()

        def visit(col,row,total):
            if col==n:
                return total==0
            if row==len(words):
                ch=result[col]
                digit=total%10
                if ch in assigned:
                    return assigned[ch]==digit and visit(col+1,0,total//10)
                if digit in used or digit==0 and ch in leading:
                    return False
                assigned[ch]=digit
                used.add(digit)
                ok=visit(col+1,0,total//10)
                used.remove(digit)
                del assigned[ch]
                return ok
            word=words[row]
            if col>=len(word):
                return visit(col,row+1,total)
            ch=word[col]
            if ch in assigned:
                return visit(col,row+1,total+assigned[ch])
            for digit in range(10):
                if digit in used or digit==0 and ch in leading:
                    continue
                assigned[ch]=digit
                used.add(digit)
                if visit(col,row+1,total+digit):
                    return True
                used.remove(digit)
                del assigned[ch]
            return False

        return visit(0,0,0)
