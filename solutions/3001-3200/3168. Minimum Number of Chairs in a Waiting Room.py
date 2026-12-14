class Solution:
    def minimumChairs(self, s: str) -> int:
        occupied = peak = 0
        for event in s:
            occupied += 1 if event == "E" else -1
            peak = max(peak, occupied)
        return peak
