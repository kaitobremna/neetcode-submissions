class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        store = {value:1 for value in nums}
        length_max=0

        for num in store:
            if num-1 not in store: #Find starting point of the sequence
                current=num
                length=1

                while current+1 in store: #Find length of sequence
                    length+=1
                    current+=1

                length_max=max(length,length_max)
        return length_max


        