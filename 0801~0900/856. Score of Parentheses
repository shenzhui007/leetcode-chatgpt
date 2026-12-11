class Solution:
    def scoreOfParentheses(self, s: str) -> int:
        depth = score = 0
        for i, char in enumerate(s):
            if char == "(":
                depth += 1
            else:
                depth -= 1
                if s[i - 1] == "(":
                    score += 1 << depth
        return score
