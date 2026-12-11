class Solution:
    def hasAllCodes(self, s: str, k: int) -> bool:
        required = 1 << k
        if len(s) - k + 1 < required:
            return False
        mask = required - 1
        code = 0
        seen = set()
        for i, digit in enumerate(s):
            code = ((code << 1) | int(digit)) & mask
            if i >= k - 1:
                seen.add(code)
                if len(seen) == required:
                    return True
        return False
