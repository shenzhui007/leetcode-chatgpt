from bisect import bisect_left
from typing import List


class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        products=sorted(products)
        result=[]
        prefix=""
        lo=0
        for ch in searchWord:
            prefix+=ch
            lo=bisect_left(products,prefix,lo)
            result.append([p for p in products[lo:lo+3] if p.startswith(prefix)])
        return result
