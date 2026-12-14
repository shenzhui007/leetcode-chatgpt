from typing import List


class Solution:
    def getWordsInLongestSubsequence(self, words: List[str], groups: List[int]) -> List[str]:
        n = len(words)
        length = [1] * n
        parent = [-1] * n
        for i, word in enumerate(words):
            for j in range(i):
                if length[j] + 1 <= length[i] or groups[j] == groups[i]:
                    continue
                if len(words[j]) != len(word):
                    continue
                if sum(a != b for a, b in zip(words[j], word)) == 1:
                    length[i] = length[j] + 1
                    parent[i] = j

        i = max(range(n), key=length.__getitem__)
        result = []
        while i != -1:
            result.append(words[i])
            i = parent[i]
        return result[::-1]
