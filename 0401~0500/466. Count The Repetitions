class Solution:
    def getMaxRepetitions(self, s1: str, n1: int, s2: str, n2: int) -> int:
        if not set(s2)<=set(s1):
            return 0
        seen={0:(0,0)}
        index=blocks=matched=0
        skipped=False
        while blocks<n1:
            for ch in s1:
                if ch==s2[index]:
                    index+=1
                    if index==len(s2):
                        index=0
                        matched+=1
            blocks+=1
            if not skipped and index in seen:
                prev,count=seen[index]
                cycle=blocks-prev
                repetitions=(n1-blocks)//cycle
                matched+=repetitions*(matched-count)
                blocks+=repetitions*cycle
                skipped=True
            else:
                seen[index]=(blocks,matched)
        return matched//n2
