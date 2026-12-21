class Solution:
    def isPalindrome(self, s: str) -> bool:
        string = s.lower()
        string = "".join(char for char in string if char.isalnum())
        reversed_string = string[::-1]
        if string == reversed_string:
            return True
        return False