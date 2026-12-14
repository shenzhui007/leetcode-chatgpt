from typing import List


class Solution:
    def findSecretWord(self, words: List[str], master: "Master") -> None:
        n = len(words)
        matches = [
            [sum(a == b for a, b in zip(word, other)) for other in words]
            for word in words
        ]
        candidates = list(range(n))
        unused = set(range(n))

        while candidates:
            viable = set(candidates)

            def score(i):
                buckets = [0] * 7
                for j in candidates:
                    buckets[matches[i][j]] += 1
                # Minimize the worst remaining bucket; prefer a viable guess.
                return max(buckets[:6]), sum(x * x for x in buckets), i not in viable, i

            guess = min(unused, key=score)
            unused.remove(guess)
            count = master.guess(words[guess])
            if count == 6:
                return
            candidates = [j for j in candidates if matches[guess][j] == count]
