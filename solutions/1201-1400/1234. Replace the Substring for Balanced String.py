from collections import Counter


class Solution:
    def balancedString(self, s: str) -> int:
        quota=len(s)//4
        outside=Counter(s)
        if max(outside.values())<=quota:
            return 0
        left=0
        answer=len(s)
        for right,ch in enumerate(s):
            outside[ch]-=1
            while max(outside.values())<=quota:
                answer=min(answer,right-left+1)
                outside[s[left]]+=1
                left+=1
        return answer
