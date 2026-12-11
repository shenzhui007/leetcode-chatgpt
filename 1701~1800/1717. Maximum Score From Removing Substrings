class Solution:
    def maximumGain(self, s: str, x: int, y: int) -> int:
        first, second = 'a', 'b'
        if x < y:
            x, y = y, x
            first, second = second, first

        def remove(chars, left, right, reward):
            stack = []
            points = 0
            for char in chars:
                if char == right and stack and stack[-1] == left:
                    stack.pop()
                    points += reward
                else:
                    stack.append(char)
            return stack, points

        remain, high = remove(s, first, second, x)
        _, low = remove(remain, second, first, y)
        return high + low
