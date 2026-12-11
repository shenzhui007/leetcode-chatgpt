class Solution:
    def peopleAwareOfSecret(self, n: int, delay: int, forget: int) -> int:
        mod = 10**9 + 7
        learned = [0] * (n + 1)
        learned[1] = 1
        active = 0
        for day in range(2, n + 1):
            if day - delay >= 1:
                active += learned[day - delay]
            if day - forget >= 1:
                active -= learned[day - forget]
            active %= mod
            learned[day] = active
        return sum(learned[max(1, n - forget + 1):]) % mod
