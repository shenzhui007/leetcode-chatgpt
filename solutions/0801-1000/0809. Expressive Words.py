from itertools import groupby
from typing import List


class Solution:
    def expressiveWords(self, s: str, words: List[str]) -> int:
        def groups(word):
            return [(char, sum(1 for _ in group)) for char, group in groupby(word)]

        target = groups(s)

        def stretchy(word):
            source = groups(word)
            if len(source) != len(target):
                return False
            return all(
                sc == tc and (sn == tn or (sn < tn and tn >= 3))
                for (sc, sn), (tc, tn) in zip(source, target)
            )

        return sum(stretchy(word) for word in words)
