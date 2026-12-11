class Solution:
    def clumsy(self, n: int) -> int:
        stack = [n]
        for i, value in enumerate(range(n-1, 0, -1)):
            op = i % 4
            if op == 0:
                stack[-1] *= value
            elif op == 1:
                term = stack[-1]
                stack[-1] = (1 if term >= 0 else -1) * (abs(term) // value)
            elif op == 2:
                stack.append(value)
            else:
                stack.append(-value)
        return sum(stack)
