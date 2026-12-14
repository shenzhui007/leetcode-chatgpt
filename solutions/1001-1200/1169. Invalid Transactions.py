from collections import defaultdict
from typing import List


class Solution:
    def invalidTransactions(self, transactions: List[str]) -> List[str]:
        groups=defaultdict(list)
        invalid=set()
        for i,line in enumerate(transactions):
            name,time,amount,city=line.split(",")
            time,amount=int(time),int(amount)
            if amount>1000:
                invalid.add(i)
            for j,other_time,other_city in groups[name]:
                if abs(time-other_time)<=60 and city!=other_city:
                    invalid.update((i,j))
            groups[name].append((i,time,city))
        return [line for i,line in enumerate(transactions) if i in invalid]
