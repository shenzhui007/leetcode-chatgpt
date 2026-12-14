from typing import List


class Solution:
    def numSmallerByFrequency(self, queries: List[str], words: List[str]) -> List[int]:
        def freq(word):
            return word.count(min(word))

        count=[0]*12
        for word in words:
            count[freq(word)]+=1
        for i in range(10,0,-1):
            count[i]+=count[i+1]
        return [count[freq(query)+1] for query in queries]
