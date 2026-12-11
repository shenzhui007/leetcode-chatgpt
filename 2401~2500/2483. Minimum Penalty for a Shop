class Solution:
    def bestClosingTime(self, customers: str) -> int:
        penalty = minimum = 0
        answer = 0
        for hour, customer in enumerate(customers, 1):
            penalty += 1 if customer == 'N' else -1
            if penalty < minimum:
                minimum = penalty
                answer = hour
        return answer
