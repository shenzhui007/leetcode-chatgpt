from typing import List

class Cashier:
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n=n
        self.factor=(100-discount)/100
        self.prices=dict(zip(products,prices))
        self.count=0

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.count+=1
        total=sum(self.prices[p]*a for p,a in zip(product,amount))
        return total*self.factor if self.count%self.n==0 else float(total)
