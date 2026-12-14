class Solution:
    def sortSentence(self, s: str) -> str:
        parts = s.split()
        words = [''] * len(parts)
        for part in parts:
            words[int(part[-1]) - 1] = part[:-1]
        return ' '.join(words)
