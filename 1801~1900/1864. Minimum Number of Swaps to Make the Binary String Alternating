class Solution:
    def minSwaps(self, s: str) -> int:
        ones = s.count('1')
        zeros = len(s) - ones
        if abs(ones - zeros) > 1:
            return -1
        mismatches = sum(int(char) != i % 2 for i, char in enumerate(s))
        if zeros > ones:
            return mismatches // 2
        if ones > zeros:
            return (len(s) - mismatches) // 2
        return min(mismatches, len(s) - mismatches) // 2
