from typing import List

class Solution:
    def peopleIndexes(self, favoriteCompanies: List[List[str]]) -> List[int]:
        companies = [set(names) for names in favoriteCompanies]
        return [i for i, names in enumerate(companies)
                if not any(i != j and names <= other for j, other in enumerate(companies))]
