class Solution:
    def numberOfPowerfulInt(self, start: int, finish: int, limit: int, s: str) -> int:
        suffix = int(s)
        scale = 10 ** len(s)
        base = limit + 1

        def count(bound):
            # Every candidate has the form prefix * scale + suffix.
            maximum = (bound - suffix) // scale
            if maximum < 0:
                return 0
            smaller = 0
            equal = True
            for ch in str(maximum):
                digit = int(ch)
                smaller *= base
                if equal:
                    smaller += min(digit, base)
                    equal = digit <= limit
            return smaller + equal

        return count(finish) - count(start - 1)
