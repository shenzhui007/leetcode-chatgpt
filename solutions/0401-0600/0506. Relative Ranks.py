from typing import List

class Solution:
    def findRelativeRanks(self, score: List[int]) -> List[str]:
        # Create a dictionary to store the scores and their corresponding positions
        score_dict = {}
        for i, s in enumerate(score):
            score_dict[s] = i
        
        # Sort the scores in decreasing order
        score_sorted = sorted(score, reverse=True)
        
        # Create a list to store the rank of each athlete
        rank = [""] * len(score)
        
        # Assign ranks to each athlete
        for i, s in enumerate(score_sorted):
            if i == 0:
                rank[score_dict[s]] = "Gold Medal"
            elif i == 1:
                rank[score_dict[s]] = "Silver Medal"
            elif i == 2:
                rank[score_dict[s]] = "Bronze Medal"
            else:
                rank[score_dict[s]] = str(i+1)
        
        return rank
