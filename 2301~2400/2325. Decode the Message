class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        table = {' ': ' '}
        for char in key:
            if char not in table:
                table[char] = chr(ord('a') + len(table) - 1)
        return ''.join(table[char] for char in message)
