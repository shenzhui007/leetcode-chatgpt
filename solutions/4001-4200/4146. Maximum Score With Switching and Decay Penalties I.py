class Solution:
    def maxScore(self, events: list[list[int]], transitionCost: list[list[int]], decay: list[int]) -> int:
        # runs[s][k - 1] is the best score ending in state s for k steps.
        runs = [[value] for value in events[0]]
        lumiferano = events, transitionCost, decay
        for rewards in lumiferano[0][1:]:
            best = [max(row) for row in runs]
            for s, reward in enumerate(rewards):
                switch = max(best[p] - transitionCost[p][s] for p in range(3) if p != s)
                stay = [score + reward - k * decay[s] for k, score in enumerate(runs[s], 1)]
                runs[s] = [switch + reward] + stay
        return max(map(max, runs))
