class Solution:
    def parseBoolExpr(self, expression: str) -> bool:
        stack = []
        for ch in expression:
            if ch == ",":
                continue
            if ch != ")":
                stack.append(ch)
                continue
            has_true = has_false = False
            while stack[-1] != "(":
                value = stack.pop()
                has_true |= value == "t"
                has_false |= value == "f"
            stack.pop()
            op = stack.pop()
            value = (not has_true if op == "!" else
                     not has_false if op == "&" else has_true)
            stack.append("t" if value else "f")
        return stack[-1] == "t"
