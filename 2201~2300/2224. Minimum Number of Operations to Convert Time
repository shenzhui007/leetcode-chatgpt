class Solution:
    def convertTime(self, current: str, correct: str) -> int:
        def minutes(time):
            hours, minutes_part = map(int, time.split(':'))
            return 60 * hours + minutes_part

        difference = minutes(correct) - minutes(current)
        moves = 0
        for increment in (60, 15, 5, 1):
            count, difference = divmod(difference, increment)
            moves += count
        return moves
