from collections import defaultdict
from typing import List


class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: List[str]) -> List[List[str]]:
        remaining=set(wordList)
        if endWord not in remaining:
            return []
        remaining.discard(beginWord)
        parents=defaultdict(set)
        layer={beginWord}
        while layer and endWord not in layer:
            following=set()
            for word in layer:
                for i,old in enumerate(word):
                    for ch in "abcdefghijklmnopqrstuvwxyz":
                        if ch==old:
                            continue
                        candidate=word[:i]+ch+word[i+1:]
                        if candidate in remaining:
                            parents[candidate].add(word)
                            following.add(candidate)
            remaining.difference_update(following)
            layer=following
        if endWord not in layer:
            return []
        result=[]
        stack=[(endWord,[endWord])]
        while stack:
            word,path=stack.pop()
            if word==beginWord:
                result.append(path[::-1])
            else:
                for previous in parents[word]:
                    stack.append((previous,path+[previous]))
        return result
