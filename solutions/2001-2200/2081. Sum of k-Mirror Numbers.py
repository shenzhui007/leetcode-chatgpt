class Solution:
    def kMirror(self, k: int, n: int) -> int:
        def mirror_in_base(value):
            original = value
            reversed_digits = 0
            while value:
                value, digit = divmod(value, k)
                reversed_digits = reversed_digits * k + digit
            return reversed_digits == original

        remaining = n
        total = 0
        start = 1
        while True:
            for odd_length in (True, False):
                for half in range(start, 10 * start):
                    prefix = str(half)
                    suffix = prefix[:-1] if odd_length else prefix
                    value = int(prefix + suffix[::-1])
                    if mirror_in_base(value):
                        total += value
                        remaining -= 1
                        if remaining == 0:
                            return total
            start *= 10
