class Solution:
    def minOperations(self, s: str, k: int) -> int:
        n = len(s)
        z = s.count("0")
        for t in range(2*n+1):
            moves = t*k
            missed = n-z if t%2 else z
            if moves >= z and (moves-z)%2 == 0 and t*n-moves >= missed:
                return t
        return -1
