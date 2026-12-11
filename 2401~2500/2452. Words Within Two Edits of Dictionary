from typing import List

class Solution:
    def twoEditWords(self, queries: List[str], dictionary: List[str]) -> List[str]:
        def within_two(query, word):
            differences = 0
            for a, b in zip(query, word):
                differences += a != b
                if differences > 2:
                    return False
            return True

        return [query for query in queries if any(within_two(query, word) for word in dictionary)]
