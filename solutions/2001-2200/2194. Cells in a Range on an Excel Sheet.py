from typing import List

class Solution:
    def cellsInRange(self, s: str) -> List[str]:
        first_col, last_col = ord(s[0]), ord(s[3])
        first_row, last_row = int(s[1]), int(s[4])
        return [f'{chr(col)}{row}' for col in range(first_col, last_col + 1)
                for row in range(first_row, last_row + 1)]
