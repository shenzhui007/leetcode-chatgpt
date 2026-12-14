from typing import List


class Solution:
    def validateCoupons(self, code: List[str], businessLine: List[str], isActive: List[bool]) -> List[str]:
        import re
        valid = {"electronics", "grocery", "pharmacy", "restaurant"}
        pairs = [(b, c) for c, b, a in zip(code, businessLine, isActive)
                 if a and b in valid and re.fullmatch("[a-zA-Z0-9_]+", c)]
        return [c for b, c in sorted(pairs)]
