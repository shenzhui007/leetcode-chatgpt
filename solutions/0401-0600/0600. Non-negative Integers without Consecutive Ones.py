class Solution:
    def findIntegers(self, n: int) -> int:
        f = [1, 2]
        for i in range(2, n.bit_length() + 1):
            f.append(f[-1] + f[-2])
        ans = prev = 0
        for i in range(n.bit_length() - 1, -1, -1):
            if n >> i & 1:
                ans += f[i]
                if prev:
                    return ans
                prev = 1
            else:
                prev = 0
        return ans + 1
