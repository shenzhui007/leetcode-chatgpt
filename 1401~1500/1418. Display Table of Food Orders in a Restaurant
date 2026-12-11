from collections import Counter, defaultdict
from typing import List

class Solution:
    def displayTable(self, orders: List[List[str]]) -> List[List[str]]:
        tables = defaultdict(Counter)
        foods = set()
        for _, table, food in orders:
            tables[int(table)][food] += 1
            foods.add(food)
        columns = sorted(foods)
        result = [['Table', *columns]]
        for table in sorted(tables):
            result.append([str(table)] + [str(tables[table][food]) for food in columns])
        return result
