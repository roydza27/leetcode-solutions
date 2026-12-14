class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_str = ""

        if s == " ":
            return True
        else:
            for i in s:
                if i.isalpha() or i.isdigit():
                    new_str += i.lower()
            
            if new_str == new_str[::-1]:
                return True

        return False
