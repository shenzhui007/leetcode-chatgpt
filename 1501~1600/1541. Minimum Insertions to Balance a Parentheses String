class Solution:
    def minInsertions(self, s: str) -> int:
        needed = inserted = 0
        for char in s:
            if char == '(':
                if needed % 2:
                    inserted += 1
                    needed -= 1
                needed += 2
            else:
                needed -= 1
                if needed < 0:
                    inserted += 1
                    needed = 1
        return inserted + needed
