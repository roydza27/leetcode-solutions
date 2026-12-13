class Solution:
    def replaceDigits(self, s: str) -> str:
        prev_alpha = ""
        new_str = ""

        for ch in s:
            if ch.isalpha():
                prev_alpha = ch       
                new_str += ch
            elif ch.isdigit():
                new_str += self.shift(prev_alpha, int(ch))             
        return new_str

    def shift(self, c: str, n: int) -> str:
        return chr(ord(c) + n)