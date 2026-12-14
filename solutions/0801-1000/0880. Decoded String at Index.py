class Solution:
    def decodeAtIndex(self, s: str, k: int) -> str:
        size = 0
        for char in s:
            if char.isdigit():
                size *= int(char)
            else:
                size += 1

        # Undo expansion instead of constructing the decoded string.
        for char in reversed(s):
            k %= size
            if char.isalpha():
                if k == 0:
                    return char
                size -= 1
            else:
                size //= int(char)
