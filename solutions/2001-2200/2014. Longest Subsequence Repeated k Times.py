from collections import Counter, deque

class Solution:
    def longestSubsequenceRepeatedK(self, s: str, k: int) -> str:
        limits = {c:n//k for c,n in Counter(s).items() if n >= k}
        letters = sorted(limits)
        queue = deque([''])
        answer = ''
        while queue:
            prefix = queue.popleft()
            for c in letters:
                if prefix.count(c) >= limits[c]:
                    continue
                candidate = prefix+c
                i = rounds = 0
                for ch in s:
                    if ch == candidate[i]:
                        i += 1
                        if i == len(candidate):
                            i = 0
                            rounds += 1
                            if rounds == k:
                                break
                if rounds == k:
                    queue.append(candidate)
                    if (len(candidate),candidate) > (len(answer),answer):
                        answer = candidate
        return answer
