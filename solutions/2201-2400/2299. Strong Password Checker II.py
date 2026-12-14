from string import ascii_lowercase, ascii_uppercase, digits

class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:
        if len(password) < 8:
            return False

        lowercase = uppercase = numeric = special = False
        previous = ''
        for char in password:
            if char == previous:
                return False
            lowercase |= char in ascii_lowercase
            uppercase |= char in ascii_uppercase
            numeric |= char in digits
            special |= char in '!@#$%^&*()-+'
            previous = char
        return lowercase and uppercase and numeric and special
