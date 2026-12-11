from typing import List

class Solution:
    def removeAnagrams(self, words: List[str]) -> List[str]:
        result = []
        previous = None
        for word in words:
            signature = sorted(word)
            if signature != previous:
                result.append(word)
                previous = signature
        return result
