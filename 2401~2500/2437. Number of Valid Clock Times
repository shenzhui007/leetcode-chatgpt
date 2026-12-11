class Solution:
    def countTime(self, time: str) -> int:
        def count(pattern, limit):
            return sum(
                all(want == '?' or want == digit for want, digit in zip(pattern, f'{value:02}'))
                for value in range(limit)
            )

        return count(time[:2], 24) * count(time[3:], 60)
