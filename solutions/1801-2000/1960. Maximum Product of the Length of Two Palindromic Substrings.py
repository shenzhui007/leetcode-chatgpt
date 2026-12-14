class Solution:
    def maxProduct(self, s: str) -> int:
        def prefix_best(word):
            n = len(word)
            radius = [0]*n
            ending = [1]*n
            left,right = 0,-1
            for i in range(n):
                k = 1 if i > right else min(radius[left+right-i],right-i+1)
                while i-k >= 0 and i+k < n and word[i-k] == word[i+k]:
                    k += 1
                radius[i] = k
                end = i+k-1
                ending[end] = max(ending[end],2*k-1)
                if end > right:
                    left,right = i-k+1,end
            for j in range(n-1,0,-1):
                ending[j-1] = max(ending[j-1],ending[j]-2)
            for j in range(1,n):
                ending[j] = max(ending[j],ending[j-1])
            return ending
        left = prefix_best(s)
        right = prefix_best(s[::-1])[::-1]
        return max(left[i]*right[i+1] for i in range(len(s)-1))
