from typing import List


class Solution:
    def findTheString(self, lcp: List[List[int]]) -> str:
        n = len(lcp)
        word = [""] * n
        letters = iter("abcdefghijklmnopqrstuvwxyz")
        for i in range(n):
            if not word[i]:
                letter = next(letters, None)
                if letter is None:
                    return ""
                word[i] = letter
                for j in range(i + 1, n):
                    if lcp[i][j]:
                        word[j] = letter

        # Check the full recurrence, including the diagonal and both triangles.
        for i in range(n - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                length = 0
                if word[i] == word[j]:
                    length = 1
                    if i + 1 < n and j + 1 < n:
                        length += lcp[i + 1][j + 1]
                if lcp[i][j] != length:
                    return ""
        return "".join(word)
