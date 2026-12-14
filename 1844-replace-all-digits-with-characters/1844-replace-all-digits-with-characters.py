class Solution:
    def replaceDigits(self, s: str) -> str:
        a = "0123456789"
        b = ""
        for i in range(1,len(s)):
            if s[i-1] not in a:
                b += s[i-1]
            if s[i] in a and i<=len(s):
                b += chr(ord(s[i-1])+int(s[i]))
        if len(s)!=len(b):
            b += s[-1]
        return b