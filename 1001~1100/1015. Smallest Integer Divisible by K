class Solution:
    def smallestRepunitDivByK(self, k: int) -> int:
        if k % 2 == 0 or k % 5 == 0:
            return -1
        residue = 0
        for length in range(1, k+1):
            residue = (10 * residue + 1) % k
            if residue == 0:
                return length
        return -1
