from typing import List

class Solution:
    def lexicalOrder(self, n: int) -> List[int]:
        result = []
        curr = 1
        
        for i in range(n):
            result.append(curr)
            
            # If curr is a multiple of 10, we can't simply multiply by 10.
            if curr * 10 <= n:
                curr *= 10
            else:
                if curr >= n:
                    curr //= 10
                curr += 1
                while curr % 10 == 0:
                    curr //= 10
                    
        return result
