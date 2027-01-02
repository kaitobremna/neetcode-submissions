class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l=0
        max_length=0
        max_freq=0
        store={}
        for r in range(len(s)):
            store[s[r]]= store.get(s[r],0) + 1
            max_freq=max(max_freq, store[s[r]])

            if (r-l+1) - max_freq > k:
                store[s[l]]-=1
                l+=1

            max_length=max(max_length, r-l+1)

        return max_length

            
        