class Solution:
    def minimizeResult(self, expression: str) -> str:
        left, right = expression.split('+')
        best = float('inf')
        answer = ''
        for opening in range(len(left)):
            outside_left = int(left[:opening] or '1')
            inside_left = int(left[opening:])
            for closing in range(1, len(right) + 1):
                inside_right = int(right[:closing])
                outside_right = int(right[closing:] or '1')
                value = outside_left * (inside_left + inside_right) * outside_right
                if value < best:
                    best = value
                    answer = f'{left[:opening]}({left[opening:]}+{right[:closing]}){right[closing:]}'
        return answer
