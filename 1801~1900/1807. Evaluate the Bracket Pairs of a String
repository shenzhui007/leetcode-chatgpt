from typing import List

class Solution:
    def evaluate(self, s: str, knowledge: List[List[str]]) -> str:
        mapping = dict(knowledge)
        result = []
        i = 0
        while i < len(s):
            if s[i] == '(':
                end = s.index(')', i + 1)
                result.append(mapping.get(s[i + 1:end], '?'))
                i = end + 1
            else:
                result.append(s[i])
                i += 1
        return ''.join(result)
