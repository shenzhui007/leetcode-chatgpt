class Solution:
    def passwordStrength(self, password: str) -> int:
        return sum(1 if c.islower() else 2 if c.isupper() else 3 if c.isdigit() else 5 for c in set(password))
