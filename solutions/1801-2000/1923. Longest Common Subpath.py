from typing import List

class Solution:
    def longestCommonSubpath(self, n: int, paths: List[List[int]]) -> int:
        base = min(paths, key=len)
        transitions = [{}]
        lengths = [0]
        links = [-1]
        last = 0
        for city in base:
            current = len(lengths)
            lengths.append(lengths[last] + 1)
            links.append(0)
            transitions.append({})
            p = last
            while p >= 0 and city not in transitions[p]:
                transitions[p][city] = current
                p = links[p]
            if p >= 0:
                q = transitions[p][city]
                if lengths[p] + 1 == lengths[q]:
                    links[current] = q
                else:
                    clone = len(lengths)
                    lengths.append(lengths[p] + 1)
                    links.append(links[q])
                    transitions.append(transitions[q].copy())
                    while p >= 0 and transitions[p].get(city) == q:
                        transitions[p][city] = clone
                        p = links[p]
                    links[q] = links[current] = clone
            last = current

        order = sorted(range(1, len(lengths)), key=lengths.__getitem__, reverse=True)
        common = lengths[:]
        for path in paths:
            if path is base:
                continue
            matches = [0] * len(lengths)
            state = length = 0
            for city in path:
                while state and city not in transitions[state]:
                    state = links[state]
                    length = min(length, lengths[state])
                if city in transitions[state]:
                    state = transitions[state][city]
                    length += 1
                    matches[state] = max(matches[state], length)
                else:
                    state = length = 0
            for state in order:
                parent = links[state]
                matches[parent] = max(matches[parent], min(matches[state], lengths[parent]))
                common[state] = min(common[state], matches[state])
        return max(common)
