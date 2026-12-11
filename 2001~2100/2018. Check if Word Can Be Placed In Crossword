from typing import List
from itertools import chain

class Solution:
    def placeWordInCrossword(self, board: List[List[str]], word: str) -> bool:
        reverse = word[::-1]
        for line in chain(board,zip(*board)):
            for part in ''.join(line).split('#'):
                if len(part) != len(word):
                    continue
                for target in (word,reverse):
                    if all(a == ' ' or a == b for a,b in zip(part,target)):
                        return True
        return False
