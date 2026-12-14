from typing import List


class Solution:
    def threeEqualParts(self, arr: List[int]) -> List[int]:
        ones = [i for i, value in enumerate(arr) if value]
        if not ones:
            return [0, len(arr) - 1]
        if len(ones) % 3:
            return [-1, -1]
        part = len(ones) // 3
        a, b, c = ones[0], ones[part], ones[2 * part]
        length = len(arr) - c
        if a + length > b or b + length > c:
            return [-1, -1]
        if arr[a:a + length] == arr[b:b + length] == arr[c:]:
            return [a + length - 1, b + length]
        return [-1, -1]
