class Solution:
    def subStrHash(self, s: str, power: int, modulo: int, k: int, hashValue: int) -> str:
        remove_factor = pow(power, k, modulo)
        current = start = 0
        for i in range(len(s) - 1, -1, -1):
            current = current * power + ord(s[i]) - 96
            if i + k < len(s):
                current -= (ord(s[i + k]) - 96) * remove_factor
            current %= modulo
            if i + k <= len(s) and current == hashValue:
                start = i
        return s[start:start + k]
