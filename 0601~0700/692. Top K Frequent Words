from collections import Counter
from typing import List

class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        # Count the frequency of each word
        word_count = Counter(words)
        
        # Sort the words based on frequency and lexicographical order
        sorted_words = sorted(word_count.keys(), key=lambda x: (-word_count[x], x))
        
        # Return the top k frequent words
        return sorted_words[:k]
