from string import hexdigits


class Solution:
    def validIPAddress(self, queryIP: str) -> str:
        def valid_octet(part):
            return (1 <= len(part) <= 3 and part.isascii() and part.isdigit()
                    and (len(part) == 1 or part[0] != '0') and int(part) <= 255)

        def valid_group(part):
            return 1 <= len(part) <= 4 and all(char in hexdigits for char in part)

        octets = queryIP.split('.')
        if len(octets) == 4 and all(map(valid_octet, octets)):
            return 'IPv4'
        groups = queryIP.split(':')
        if len(groups) == 8 and all(map(valid_group, groups)):
            return 'IPv6'
        return 'Neither'
