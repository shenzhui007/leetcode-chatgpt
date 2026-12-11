from collections import deque
from typing import List


class StreamChecker:
    def __init__(self, words: List[str]):
        self.trie = {}
        self.stream = deque(maxlen=max(map(len, words)))
        for word in words:
            node = self.trie
            for ch in reversed(word):
                node = node.setdefault(ch, {})
            node[""] = True

    def query(self, letter: str) -> bool:
        self.stream.append(letter)
        node = self.trie
        for ch in reversed(self.stream):
            if ch not in node:
                return False
            node = node[ch]
            if "" in node:
                return True
        return False
