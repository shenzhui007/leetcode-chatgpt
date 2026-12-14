class Solution:
    def canBeValid(self, s: str, locked: str) -> bool:
        if len(s) % 2:
            return False

        available = 0
        for char, state in zip(s, locked):
            available += 1 if state == '0' or char == '(' else -1
            if available < 0:
                return False

        available = 0
        for char, state in zip(reversed(s), reversed(locked)):
            available += 1 if state == '0' or char == ')' else -1
            if available < 0:
                return False
        return True
