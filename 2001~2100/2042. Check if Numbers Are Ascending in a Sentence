class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        previous = 0
        for word in s.split():
            if word.isdigit():
                value = int(word)
                if value <= previous:
                    return False
                previous = value
        return True
