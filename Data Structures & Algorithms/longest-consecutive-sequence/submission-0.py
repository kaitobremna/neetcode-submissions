class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        store = {value: 1 for value in nums}
        length_max=0
        length=0
        for num in store:
            if num-1 not in store: #Find starting point of the sequence
                length=1 

                while num+length in store: #Find length of sequence
                    length+=1

                length_max=max(length,length_max)
                
        return length_max


        