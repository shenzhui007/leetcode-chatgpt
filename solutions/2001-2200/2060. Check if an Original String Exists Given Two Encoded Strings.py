from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        m,n = len(s1),len(s2)

        @lru_cache(None)
        def match(i,j,delta):
            if i == m and j == n:
                return delta == 0
            if delta <= 0 and i < m:
                k,value = i,0
                while k < m and s1[k].isdigit():
                    value = value*10+int(s1[k])
                    k += 1
                    if match(k,j,delta+value):
                        return True
            if delta >= 0 and j < n:
                k,value = j,0
                while k < n and s2[k].isdigit():
                    value = value*10+int(s2[k])
                    k += 1
                    if match(i,k,delta-value):
                        return True
            if delta > 0:
                return j < n and s2[j].isalpha() and match(i,j+1,delta-1)
            if delta < 0:
                return i < m and s1[i].isalpha() and match(i+1,j,delta+1)
            return i < m and j < n and s1[i].isalpha() and s1[i] == s2[j] and match(i+1,j+1,0)

        return match(0,0,0)
