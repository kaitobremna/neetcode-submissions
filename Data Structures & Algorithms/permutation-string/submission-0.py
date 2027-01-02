class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        l=0
        r=k
        letters1={}
        for letter in s1:
            letters1[letter]=letters1.get(letter, 0)+1 
        letters2={}

        while r<=len(s2):
            for i in range(r-l):
                letters2[s2[i+l]]= letters2.get(s2[i+l], 0)+1
            
            if letters2 == letters1:
                return True
            
            r+=1
            l+=1
            letters2.clear()
        return False

