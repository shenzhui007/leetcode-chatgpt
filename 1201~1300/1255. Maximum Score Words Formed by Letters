from collections import Counter
from typing import List


class Solution:
    def maxScoreWords(self, words: List[str], letters: List[str], score: List[int]) -> int:
        count=Counter(letters)
        candidates=[]
        for word in words:
            needed=Counter(word)
            if all(count[ch]>=quantity for ch,quantity in needed.items()):
                gain=sum(score[ord(ch)-97]*quantity for ch,quantity in needed.items())
                candidates.append((needed,gain))

        def visit(i):
            if i==len(candidates):
                return 0
            needed,gain=candidates[i]
            best=visit(i+1)
            if all(count[ch]>=quantity for ch,quantity in needed.items()):
                count.subtract(needed)
                best=max(best,gain+visit(i+1))
                count.update(needed)
            return best

        return visit(0)
