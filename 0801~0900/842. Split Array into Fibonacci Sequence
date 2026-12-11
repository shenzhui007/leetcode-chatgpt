from typing import List


class Solution:
    def splitIntoFibonacci(self, num: str) -> List[int]:
        limit = 2**31 - 1
        n = len(num)
        for i in range(1, min(n - 1, 10) + 1):
            if i > 1 and num[0] == "0":
                break
            a = int(num[:i])
            if a > limit:
                break
            for j in range(i + 1, min(n - 1, i + 10) + 1):
                if j > i + 1 and num[i] == "0":
                    break
                b = int(num[i:j])
                if b > limit:
                    break
                sequence = [a, b]
                end = j
                while end < n:
                    value = sequence[-1] + sequence[-2]
                    if value > limit or not num.startswith(str(value), end):
                        break
                    sequence.append(value)
                    end += len(str(value))
                if end == n and len(sequence) >= 3:
                    return sequence
        return []
