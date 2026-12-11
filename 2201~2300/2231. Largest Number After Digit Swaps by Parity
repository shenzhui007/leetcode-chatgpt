class Solution:
    def largestInteger(self, num: int) -> int:
        digits = list(map(int, str(num)))
        groups = [[], []]
        for digit in digits:
            groups[digit % 2].append(digit)
        for group in groups:
            group.sort()

        answer = 0
        for digit in digits:
            answer = 10 * answer + groups[digit % 2].pop()
        return answer
