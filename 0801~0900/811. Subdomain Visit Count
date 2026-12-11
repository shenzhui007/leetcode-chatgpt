from collections import Counter
from typing import List


class Solution:
    def subdomainVisits(self, cpdomains: List[str]) -> List[str]:
        counts = Counter()
        for entry in cpdomains:
            count, domain = entry.split()
            labels = domain.split(".")
            for i in range(len(labels)):
                counts[".".join(labels[i:])] += int(count)
        return [f"{count} {domain}" for domain, count in counts.items()]
