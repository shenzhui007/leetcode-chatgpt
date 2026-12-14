from collections import Counter
from typing import List

class Solution:
    def largestWordCount(self, messages: List[str], senders: List[str]) -> str:
        counts = Counter()
        for sender, message in zip(senders, messages):
            counts[sender] += message.count(' ') + 1
        return max(counts, key=lambda sender: (counts[sender], sender))
