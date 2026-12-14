from collections import Counter


class Solution:
    def maxFreq(self, s: str, maxLetters: int, minSize: int, maxSize: int) -> int:
        frequencies=Counter()
        window=Counter()
        for i,ch in enumerate(s):
            window[ch]+=1
            if i>=minSize:
                old=s[i-minSize]
                window[old]-=1
                if not window[old]:
                    del window[old]
            if i+1>=minSize and len(window)<=maxLetters:
                frequencies[s[i+1-minSize:i+1]]+=1
        return max(frequencies.values(),default=0)
