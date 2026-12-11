class Solution:
    def minSwaps(self, s: str) -> int:
        balance = deficit = 0
        for c in s:
            balance += 1 if c == '[' else -1
            deficit = max(deficit,-balance)
        return (deficit+1)//2
