class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        opening = missing = 0
        for char in s:
            if char == "(":
                opening += 1
            elif opening:
                opening -= 1
            else:
                missing += 1
        return missing + opening
