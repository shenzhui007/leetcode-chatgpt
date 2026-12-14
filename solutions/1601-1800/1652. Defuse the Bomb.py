from typing import List

class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        n = len(code)
        if k == 0:
            return [0] * n

        left, right = (1, k + 1) if k > 0 else (k, 0)
        window = sum(code[i % n] for i in range(left, right))
        result = []
        for _ in code:
            result.append(window)
            window += code[right % n] - code[left % n]
            left += 1
            right += 1
        return result
