class Solution:
    def numberOfUniqueGoodSubsequences(self, binary: str) -> int:
        mod = 10**9+7
        zero = one = has_zero = 0
        for c in binary:
            if c == '0':
                zero = (zero+one)%mod
                has_zero = 1
            else:
                one = (zero+one+1)%mod
        return (zero+one+has_zero)%mod
