from typing import List


class Solution:
    def findGoodIntegers(self, n: int) -> List[int]:
        return [x for x in GOOD if x <= n]


def generate():
    seen, good = set(), set()
    cubes = [i**3 for i in range(1, 1001)]
    for i, x in enumerate(cubes):
        for y in cubes[i:]:
            if x+y > 10**9:
                break
            if x+y in seen:
                good.add(x+y)
            seen.add(x+y)
    return sorted(good)


GOOD = generate()
