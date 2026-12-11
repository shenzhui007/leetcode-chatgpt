class Solution:
    def modifyString(self, s: str) -> str:
        chars = list(s)
        for i, char in enumerate(chars):
            if char == '?':
                before = chars[i - 1] if i else ''
                after = chars[i + 1] if i + 1 < len(chars) else ''
                chars[i] = next(letter for letter in 'abc' if letter not in (before, after))
        return ''.join(chars)
