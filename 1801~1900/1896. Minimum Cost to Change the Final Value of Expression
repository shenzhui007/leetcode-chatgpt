class Solution:
    def minOperationsToFlip(self, expression: str) -> int:
        def combine(left, right, operator):
            result = [float('inf'), float('inf')]
            for a in range(2):
                for b in range(2):
                    for op in ('&', '|'):
                        value = a & b if op == '&' else a | b
                        cost = left[a] + right[b] + (op != operator)
                        result[value] = min(result[value], cost)
            return result

        stack = []
        current = None
        operator = None
        for char in expression:
            if char == '(':
                stack.append((current, operator))
                current = operator = None
                continue
            if char in '&|':
                operator = char
                continue
            if char == ')':
                value = current
                current, operator = stack.pop()
            else:
                digit = int(char)
                value = [digit, 1 - digit]
            current = value if current is None else combine(current, value, operator)
        return max(current)
