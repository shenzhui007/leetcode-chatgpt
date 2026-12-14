class ExamTracker:
    def __init__(self):
        self.times = []
        self.sums = [0]

    def record(self, time: int, score: int) -> None:
        self.times.append(time)
        self.sums.append(self.sums[-1]+score)

    def totalScore(self, startTime: int, endTime: int) -> int:
        from bisect import bisect_left, bisect_right
        i = bisect_left(self.times, startTime)
        j = bisect_right(self.times, endTime)
        return self.sums[j]-self.sums[i]
