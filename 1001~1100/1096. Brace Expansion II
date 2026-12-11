from typing import List


class Solution:
    def braceExpansionII(self, expression: str) -> List[str]:
        i = 0

        def parse():
            nonlocal i
            union = set()
            product = {""}
            while i < len(expression) and expression[i] != "}":
                ch = expression[i]
                if ch == ",":
                    union.update(product)
                    product = {""}
                    i += 1
                    continue
                if ch == "{":
                    i += 1
                    factor = parse()
                    i += 1
                else:
                    factor = {ch}
                    i += 1
                product = {a+b for a in product for b in factor}
            return union | product

        return sorted(parse())
