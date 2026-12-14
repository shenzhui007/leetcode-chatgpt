class Solution:
    def isLongPressedName(self, name: str, typed: str) -> bool:
        i = 0
        for j, char in enumerate(typed):
            if i < len(name) and char == name[i]:
                i += 1
            elif j == 0 or char != typed[j - 1]:
                return False
        return i == len(name)
