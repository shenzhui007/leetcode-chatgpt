from typing import List


class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        addresses = set()
        for email in emails:
            local, domain = email.split("@", 1)
            normalized = local.split("+", 1)[0].replace(".", "")
            addresses.add((normalized, domain))
        return len(addresses)
