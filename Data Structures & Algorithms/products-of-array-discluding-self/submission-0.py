from math import floor

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #-> Find prefix array
        #-> Find suffix array
        #-> Multiply prefix and suffix arrays
        output = [1]*len(nums)
        prefix = 1
        for i in range(len(nums)):
            output[i]=prefix
            prefix*=nums[i]
        
        suffix=1
        for j in range(len(nums)-1,-1,-1):
            output[j]*=suffix
            suffix*=nums[j]

        return output



        
        