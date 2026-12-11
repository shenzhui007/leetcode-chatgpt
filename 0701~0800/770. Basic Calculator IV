import re
from collections import defaultdict
from typing import List

class Solution:
    def basicCalculatorIV(self, expression: str, evalvars: List[str], evalints: List[int]) -> List[str]:
        values=dict(zip(evalvars,evalints))
        tokens=re.findall(r'[a-z]+|[0-9]+|[()+*-]',expression)
        i=0
        def add(a,b,sign=1):
            c=defaultdict(int,a)
            for m,v in b.items():
                c[m]+=sign*v
            return {m:v for m,v in c.items() if v}
        def mul(a,b):
            c=defaultdict(int)
            for m,v in a.items():
                for n,w in b.items():
                    c[tuple(sorted(m+n))]+=v*w
            return {m:v for m,v in c.items() if v}
        def atom():
            nonlocal i
            t=tokens[i]
            i+=1
            if t=='(':
                p=expr()
                i+=1
                return p
            if t.isdigit():
                return {():int(t)}
            return {():values[t]} if t in values else {(t,):1}
        def term():
            nonlocal i
            p=atom()
            while i<len(tokens) and tokens[i]=='*':
                i+=1
                p=mul(p,atom())
            return p
        def expr():
            nonlocal i
            p=term()
            while i<len(tokens) and tokens[i] in ('+','-'):
                sign=1 if tokens[i]=='+' else -1
                i+=1
                p=add(p,term(),sign)
            return p
        p=expr()
        return ['*'.join([str(p[m]),*m]) for m in sorted(p,key=lambda m:(-len(m),m)) if p[m]]
