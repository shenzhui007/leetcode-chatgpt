class Solution:
    def compressedString(self, word: str) -> str:
        parts = []
        start = 0
        while start < len(word):
            end = start + 1
            while end < len(word) and end - start < 9 and word[end] == word[start]:
                end += 1
            parts.append(str(end - start) + word[start])
            start = end
        return "".join(parts)
