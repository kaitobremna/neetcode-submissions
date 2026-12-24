class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        big_dict = {}
        for word in strs:
            count = [0]*26
            for letter in word:
                count[ord(letter)-ord('a')] += 1 #Maps each letter to their order in the alphabet
            ana = tuple(count)
            if ana not in big_dict:
                big_dict[ana] = []
            big_dict[ana].append(word)
        return list(big_dict.values())
        
