class Solution:
    def makeGood(self, s: str) -> str:
        letters = []
        for char in s:
            if letters and char != letters[-1] and char.lower() == letters[-1].lower():
                letters.pop()
            else:
                letters.append(char)
        return ''.join(letters)
