from collections import Counter
from typing import List


class Solution:
    def shortestSubstrings(self, arr: List[str]) -> List[str]:
        # Multiple occurrences within the same word count as a single owner.
        parts = [{word[i:j] for i in range(len(word)) for j in range(i + 1, len(word) + 1)}
                 for word in arr]
        owners = Counter(s for group in parts for s in group)
        answer = []
        for group in parts:
            unique = (s for s in group if owners[s] == 1)
            answer.append(min(unique, key=lambda s: (len(s), s), default=""))
        return answer
