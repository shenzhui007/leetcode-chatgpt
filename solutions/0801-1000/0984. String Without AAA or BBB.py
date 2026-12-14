class Solution:
    def strWithout3a3b(self, a: int, b: int) -> str:
        result = []
        while a or b:
            if len(result) >= 2 and result[-2] == result[-1]:
                use_a = result[-1] == "b"
            else:
                use_a = a >= b
            if use_a:
                result.append("a")
                a -= 1
            else:
                result.append("b")
                b -= 1
        return "".join(result)
