class Solution:
    def sumOfNumbers(self, l: int, r: int, k: int) -> int:
        mod = 1000000007
        places = (pow(10, k, mod)-1)*pow(9, -1, mod)%mod
        return places*sum(range(l, r+1))*pow(r-l+1, k-1, mod)%mod
