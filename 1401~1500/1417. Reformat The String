class Solution:
    def reformat(self, s: str) -> str:
        digits = [c for c in s if c.isdigit()]
        letters = [c for c in s if c.isalpha()]
        if abs(len(digits) - len(letters)) > 1:
            return ''
        first, second = (digits, letters) if len(digits) >= len(letters) else (letters, digits)
        return ''.join(a + b for a, b in zip(first, second)) + ''.join(first[len(second):])
