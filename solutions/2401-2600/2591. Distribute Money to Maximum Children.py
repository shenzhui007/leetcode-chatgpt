class Solution:
    def distMoney(self, money: int, children: int) -> int:
        if money < children:
            return -1
        if money > 8 * children:
            return children - 1
        eights, extra = divmod(money - children, 7)
        if eights == children - 1 and extra == 3:
            return eights - 1
        return eights
