class Solution:
    def countValidSubstrings(self, s: str) -> int:
        a = ab = abc = -1
        ans = 0
        for i, c in enumerate(s):
            if c == "a":
                a = i
            elif c == "b":
                ab = a
            else:
                abc = ab
            ans += i - abc
        return ans
