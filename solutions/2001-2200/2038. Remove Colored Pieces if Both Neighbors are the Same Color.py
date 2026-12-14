class Solution:
    def winnerOfGame(self, colors: str) -> bool:
        difference = 0
        for i in range(1,len(colors)-1):
            if colors[i-1] == colors[i] == colors[i+1]:
                difference += 1 if colors[i] == 'A' else -1
        return difference > 0
