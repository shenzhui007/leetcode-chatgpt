from array import array

class Solution:
    def numberOfCombinations(self, num: str) -> int:
        if num[0] == '0':
            return 0
        n = len(num)
        mod = 10**9+7
        dp = [None]*n
        lcp = [0]*(n+1)
        for i in range(n-1,-1,-1):
            current = [0]*(n+1)
            for j in range(i+1,n):
                if num[i] == num[j]:
                    current[j] = lcp[j+1]+1
            lcp = current
            row = array('I',[0])*(n-i+2)
            dp[i] = row
            if num[i] == '0':
                continue
            total = 0
            for length in range(n-i,0,-1):
                j = i+length
                if j == n:
                    ways = 1
                elif j+length > n:
                    ways = 0
                else:
                    common = lcp[j]
                    if common >= length or num[i+common] < num[j+common]:
                        ways = dp[j][length]
                    else:
                        ways = dp[j][length+1]
                total += ways
                if total >= mod:
                    total -= mod
                row[length] = total
        return dp[0][1]
