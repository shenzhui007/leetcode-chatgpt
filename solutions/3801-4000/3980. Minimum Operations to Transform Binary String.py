class Solution:
    def minOperations(self, s1: str, s2: str) -> int:
        if s1 == "1" and s2 == "0":
            return -1
        pairs = i = 0
        while i < len(s1):
            if s1[i] == "1" and s2[i] == "0":
                pairs += 1
                i += 2
            else:
                i += 1
        return 3*pairs+s2.count("1")-s1.count("1")
