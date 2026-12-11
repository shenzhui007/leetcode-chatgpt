class Solution:
    def decodeCiphertext(self, encodedText: str, rows: int) -> str:
        columns = len(encodedText) // rows
        result = []
        for start in range(columns):
            for row in range(min(rows, columns - start)):
                result.append(encodedText[row * columns + start + row])
        return ''.join(result).rstrip(' ')
