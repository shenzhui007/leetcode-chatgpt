from collections import Counter
from typing import List


class Solution:
    def findNumOfValidWords(self, words: List[str], puzzles: List[str]) -> List[int]:
        def mask(word):
            value=0
            for ch in word:
                value|=1<<(ord(ch)-97)
            return value

        counts=Counter()
        for word in words:
            bits=mask(word)
            if bits.bit_count()<=7:
                counts[bits]+=1
        output=[]
        for puzzle in puzzles:
            first=mask(puzzle[0])
            rest=mask(puzzle[1:])
            sub=rest
            total=0
            while True:
                total+=counts[sub|first]
                if sub==0:
                    break
                sub=(sub-1)&rest
            output.append(total)
        return output
