class Solution:
    def minimumPartition(self, s: str, k: int) -> int:
        parts, current = 1, 0
        for char in s:
            digit = int(char)
            if digit > k:
                return -1
            if current * 10 + digit <= k:
                current = current * 10 + digit
            else:
                parts += 1
                current = digit
        return parts
