from collections import Counter

class Solution:
    def robotWithString(self, s: str) -> str:
        remaining = Counter(s)
        smallest = ord('a')
        stack = []
        output = []
        for char in s:
            remaining[char] -= 1
            while smallest <= ord('z') and not remaining[chr(smallest)]:
                smallest += 1
            stack.append(char)
            while stack and ord(stack[-1]) <= smallest:
                output.append(stack.pop())
        return ''.join(output)
