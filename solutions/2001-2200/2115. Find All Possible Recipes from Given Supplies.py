from collections import defaultdict, deque
from typing import List

class Solution:
    def findAllRecipes(self, recipes: List[str], ingredients: List[List[str]],
                       supplies: List[str]) -> List[str]:
        requires = defaultdict(list)
        missing = {}
        for recipe, needed in zip(recipes, ingredients):
            missing[recipe] = len(needed)
            for ingredient in needed:
                requires[ingredient].append(recipe)

        available = deque(supplies)
        answer = []
        while available:
            ingredient = available.popleft()
            for recipe in requires.get(ingredient, ()):
                missing[recipe] -= 1
                if missing[recipe] == 0:
                    answer.append(recipe)
                    available.append(recipe)
        return answer
