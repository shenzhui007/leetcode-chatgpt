class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def previous(text, i):
            skipped = 0
            while i >= 0:
                if text[i] == "#":
                    skipped += 1
                elif skipped:
                    skipped -= 1
                else:
                    break
                i -= 1
            return i

        i, j = len(s) - 1, len(t) - 1
        while i >= 0 or j >= 0:
            i, j = previous(s, i), previous(t, j)
            if i < 0 or j < 0:
                return i == j
            if s[i] != t[j]:
                return False
            i -= 1
            j -= 1
        return True
