class Solution:
    def checkPalindromeFormation(self, a: str, b: str) -> bool:
        def is_palindrome(text, left, right):
            while left < right:
                if text[left] != text[right]:
                    return False
                left += 1
                right -= 1
            return True

        def check(prefix, suffix):
            left, right = 0, len(prefix) - 1
            while left < right and prefix[left] == suffix[right]:
                left += 1
                right -= 1
            return is_palindrome(prefix, left, right) or is_palindrome(suffix, left, right)

        return check(a, b) or check(b, a)
