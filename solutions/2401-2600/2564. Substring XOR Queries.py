from typing import List


class Solution:
    def substringXorQueries(self, s: str, queries: List[List[int]]) -> List[List[int]]:
        needed = {a ^ b for a, b in queries}
        width = max(needed).bit_length() or 1
        found = {}
        for left, bit in enumerate(s):
            if not needed:
                break
            # A shortest answer starting with zero consists of that zero alone.
            end = left + 1 if bit == "0" else min(len(s), left + width)
            value = 0
            for right in range(left, end):
                value = 2 * value + (s[right] == "1")
                if value in needed:
                    found[value] = [left, right]
                    needed.remove(value)
        return [found.get(a ^ b, [-1, -1]) for a, b in queries]
