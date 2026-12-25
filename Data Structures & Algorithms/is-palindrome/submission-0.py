class Solution:
    def isPalindrome(self, s: str) -> bool:
        r=""
        for i in range(len(s)-1,-1,-1):
            if s[i].isalnum():
                r += s[i]
        r=r.lower()
        print(r)
        s = ''.join(c.lower() for c in s if c.isalnum())
        print(s)
        return r == s