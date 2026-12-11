class Solution:
    def smallestSubsequence(self, s: str, k: int, letter: str, repetition: int) -> str:
        remaining = s.count(letter)
        need = repetition
        stack = []
        for i,c in enumerate(s):
            while (stack and stack[-1] > c and len(stack)-1+len(s)-i >= k
                   and (stack[-1] != letter or remaining > need)):
                if stack.pop() == letter:
                    need += 1
            if len(stack) < k:
                if c == letter:
                    stack.append(c)
                    need -= 1
                elif k-len(stack) > need:
                    stack.append(c)
            remaining -= c == letter
        return ''.join(stack)
