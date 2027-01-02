class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l=0
        r=0
        letters1={}
        letters2={}
        shortest=""
        min_length=float("inf")


        if len(t)>len(s):
            return ""

        for letter in t:
            letters1[letter]=letters1.get(letter,0)+1

        while r<len(s):
            letters2[s[r]]=letters2.get(s[r],0)+1
            matching=True
            for key in letters1:
                if letters1[key]>letters2.get(key,0):
                    matching=False
                    break
                    
            while matching:
                if r-l+1<min_length:
                    shortest=s[l:r+1]
                    min_length=len(shortest)
                letters2[s[l]]-=1
                if letters1.get(s[l],0)>letters2.get(s[l],0):
                    matching=False

                if letters2[s[l]]==0:
                    del letters2[s[l]]
    
                l+=1
            r+=1

        return shortest