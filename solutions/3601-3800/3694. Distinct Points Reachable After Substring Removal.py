class Solution:
    def distinctPoints(self, s: str, k: int) -> int:
        move = {"U": 1j, "D": -1j, "L": -1, "R": 1}
        pos = sum(move[c] for c in s[:k])
        seen = {pos}
        for i in range(k, len(s)):
            pos += move[s[i]]-move[s[i-k]]
            seen.add(pos)
        return len(seen)
