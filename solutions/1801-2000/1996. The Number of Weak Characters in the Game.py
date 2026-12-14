from typing import List

class Solution:
    def numberOfWeakCharacters(self, properties: List[List[int]]) -> int:
        properties.sort(key=lambda p:(-p[0],p[1]))
        max_defense = result = 0
        for attack,defense in properties:
            result += defense < max_defense
            max_defense = max(max_defense,defense)
        return result
