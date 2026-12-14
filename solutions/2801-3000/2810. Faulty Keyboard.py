from collections import deque


class Solution:
    def finalString(self, s: str) -> str:
        chars = deque()
        backwards = False
        for ch in s:
            if ch == 'i':
                backwards = not backwards
            elif backwards:
                chars.appendleft(ch)
            else:
                chars.append(ch)
        return ''.join(reversed(chars) if backwards else chars)
