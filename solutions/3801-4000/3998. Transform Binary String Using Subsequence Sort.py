from typing import List


class Solution:
    def transformStr(self, s: str, strs: List[str]) -> List[bool]:
        ones = s.count("1")

        def ok(t):
            extra = ones-t.count("1")
            if not 0 <= extra <= t.count("?"):
                return False
            balance = 0
            for a, b in zip(reversed(s), reversed(t)):
                balance += (b == "1")-(a == "1")
                if b == "?" and extra:
                    balance += 1
                    extra -= 1
                if balance < 0:
                    return False
            return True

        return list(map(ok, strs))
