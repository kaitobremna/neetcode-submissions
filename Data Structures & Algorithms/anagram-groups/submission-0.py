class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        big_dict = {}
        for word in strs:
            count={}
            for letter in word:
                count[letter] = count.get(letter, 0) + 1
            ana = tuple(sorted(count.items()))
            if ana not in big_dict:
                big_dict[ana] = []
            big_dict[ana].append(word)
        return list(big_dict.values())
        
