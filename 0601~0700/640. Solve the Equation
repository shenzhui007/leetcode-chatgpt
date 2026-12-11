import re

class Solution:
    def solveEquation(self, equation: str) -> str:
        def parse(s):
            x = c = 0
            for term in re.findall(r'[+-]?[^+-]+', s):
                if term.endswith('x'):
                    coef = term[:-1]
                    x += int(coef) if coef not in ('', '+', '-') else (-1 if coef == '-' else 1)
                else:
                    c += int(term)
            return x, c
        left, right = map(parse, equation.split('='))
        a, b = left[0] - right[0], right[1] - left[1]
        if not a:
            return 'No solution' if b else 'Infinite solutions'
        return f'x={b // a}'
