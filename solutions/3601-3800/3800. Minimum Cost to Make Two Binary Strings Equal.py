class Solution:
    def minimumCost(self, s: str, t: str, flipCost: int, swapCost: int, crossCost: int) -> int:
        a = sum(x == "0" and y == "1" for x, y in zip(s, t))
        b = sum(x == "1" and y == "0" for x, y in zip(s, t))
        pairs, single = divmod(abs(a-b), 2)
        return (min(a, b)*min(2*flipCost, swapCost)
                + pairs*min(2*flipCost, swapCost+crossCost)+single*flipCost)
