from typing import List


class Solution:
    def ambiguousCoordinates(self, s: str) -> List[str]:
        def valid_numbers(digits):
            if len(digits) == 1 or digits[0] != "0":
                yield digits
            if digits[-1] == "0":
                return
            for i in range(1, len(digits)):
                if i == 1 or digits[0] != "0":
                    yield digits[:i] + "." + digits[i:]

        digits = s[1:-1]
        return [
            f"({left}, {right})"
            for split in range(1, len(digits))
            for left in valid_numbers(digits[:split])
            for right in valid_numbers(digits[split:])
        ]
