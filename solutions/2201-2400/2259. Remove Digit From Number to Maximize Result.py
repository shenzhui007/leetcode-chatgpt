class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        remove = 0
        for i, char in enumerate(number):
            if char == digit:
                remove = i
                if i + 1 < len(number) and number[i + 1] > char:
                    break
        return number[:remove] + number[remove + 1:]
