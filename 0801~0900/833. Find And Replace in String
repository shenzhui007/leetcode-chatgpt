from typing import List


class Solution:
    def findReplaceString(self, s: str, indices: List[int], sources: List[str], targets: List[str]) -> str:
        result = []
        last = 0
        for index, source, target in sorted(zip(indices, sources, targets)):
            if s.startswith(source, index):
                result.append(s[last:index])
                result.append(target)
                last = index + len(source)
        result.append(s[last:])
        return "".join(result)
