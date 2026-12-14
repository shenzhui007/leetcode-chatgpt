class Solution:
    def processStr(self, s: str) -> str:
        a = []
        for c in s:
            if c == "*":
                if a:
                    a.pop()
            elif c == "%":
                a.reverse()
            elif c == "#":
                a *= 2
            else:
                a.append(c)
        return "".join(a)
