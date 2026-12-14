class Solution:
    def nextBeautifulNumber(self, n: int) -> int:
        length = len(str(n))
        for size in (length,length+1):
            best = 10**size
            counts = [0]*(size+1)

            def arrange(left,value):
                nonlocal best
                if value*10**left >= best:
                    return
                if left == 0:
                    if value > n:
                        best = value
                    return
                for digit in range(1,size+1):
                    if counts[digit]:
                        counts[digit] -= 1
                        arrange(left-1,10*value+digit)
                        counts[digit] += 1

            def choose(digit,remaining):
                if remaining == 0:
                    arrange(size,0)
                elif digit <= remaining:
                    choose(digit+1,remaining)
                    counts[digit] = digit
                    choose(digit+1,remaining-digit)
                    counts[digit] = 0

            choose(1,size)
            if best < 10**size:
                return best
