class Solution:
    def uniqueLetterString(self, s: str) -> int:
        # Track the last two occurrences of each letter.
        previous = [-1] * 26
        before_previous = [-1] * 26
        answer = 0
        for i, char in enumerate(s):
            c = ord(char) - ord("A")
            # The prior occurrence is unique for these choices of boundaries.
            answer += (previous[c] - before_previous[c]) * (i - previous[c])
            before_previous[c], previous[c] = previous[c], i

        for c in range(26):
            answer += (previous[c] - before_previous[c]) * (len(s) - previous[c])
        return answer
