class Solution:
    def removeStars(self, s: str) -> str:
        retained = []
        for char in s:
            if char == '*':
                retained.pop()
            else:
                retained.append(char)
        return ''.join(retained)
