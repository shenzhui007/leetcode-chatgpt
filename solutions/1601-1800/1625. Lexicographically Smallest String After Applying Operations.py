class Solution:
    def findLexSmallestString(self, s: str, a: int, b: int) -> str:
        seen = {s}
        stack = [s]
        smallest = s
        shifted_digit = {str(i): str((i + a) % 10) for i in range(10)}
        while stack:
            current = stack.pop()
            smallest = min(smallest, current)
            shifted = ''.join(shifted_digit[char] if i % 2 else char
                              for i, char in enumerate(current))
            rotated = current[-b:] + current[:-b]
            for state in (shifted, rotated):
                if state not in seen:
                    seen.add(state)
                    stack.append(state)
        return smallest
