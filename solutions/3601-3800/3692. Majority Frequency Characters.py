class Solution:
    def majorityFrequencyGroup(self, s: str) -> str:
        from collections import Counter
        freq = Counter(s)
        sizes = Counter(freq.values())
        k = max(sizes, key=lambda x: (sizes[x], x))
        return "".join(c for c in freq if freq[c] == k)
