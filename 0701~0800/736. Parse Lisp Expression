import re
from collections import defaultdict

class Solution:
    def evaluate(self, expression: str) -> int:
        tokens = re.findall(r'[()]|[^() ]+', expression)
        i = 0
        env = defaultdict(list)

        def val():
            nonlocal i
            t = tokens[i]
            i += 1
            if t != '(':
                return int(t) if t[0] == '-' or t[0].isdigit() else env[t][-1]
            op = tokens[i]
            i += 1
            if op in ('add','mult'):
                a,b = val(),val()
                result = a+b if op == 'add' else a*b
            else:
                bound = []
                while tokens[i][0].isalpha() and tokens[i+1] != ')':
                    name = tokens[i]
                    i += 1
                    env[name].append(val())
                    bound.append(name)
                result = val()
                for name in reversed(bound):
                    env[name].pop()
            i += 1
            return result
        return val()
