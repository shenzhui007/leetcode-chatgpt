class Solution:
    def longestDecomposition(self, text: str) -> int:
        left,right=0,len(text)
        answer=0
        while left<right:
            for length in range(1,(right-left)//2+1):
                if text[left:left+length]==text[right-length:right]:
                    answer+=2
                    left+=length
                    right-=length
                    break
            else:
                return answer+1
        return answer
