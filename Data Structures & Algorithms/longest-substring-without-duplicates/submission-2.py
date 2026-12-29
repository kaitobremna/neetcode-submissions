class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        max_length=0
        l=0
        r=0
        
        while r<len(s):
            if s[r] in seen:
                seen.pop(s[l])
                l+=1
            else:
                seen[s[r]]=1
                r+=1
                max_length=max(max_length,r-l)
        return max_length
        