class Solution:
    def removeAlmostEqualCharacters(self, word: str) -> int:
        changes = 0
        i = 1
        while i < len(word):
            if abs(ord(word[i]) - ord(word[i - 1])) <= 1:
                # Replace word[i] with a letter compatible with both neighbors.
                changes += 1
                i += 2
            else:
                i += 1
        return changes
