class Solution:
    def maxConsecutiveAnswers(self, answerKey: str, k: int) -> int:
        left = t = f = best = 0
        for right,c in enumerate(answerKey):
            t += c == 'T'
            f += c == 'F'
            while min(t,f) > k:
                t -= answerKey[left] == 'T'
                f -= answerKey[left] == 'F'
                left += 1
            best = max(best,right-left+1)
        return best
