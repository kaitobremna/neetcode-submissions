class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        out = []
        for i in range(len(nums)):
            if i > 0 and nums[i-1]==nums[i]:
                continue
            left=i+1
            right=len(nums)-1
            while left<right:
                if -nums[i]>nums[left]+nums[right]: #Since nums[i]+nums[k]+nums[j]==0
                    left+=1
                elif -nums[i]<nums[left]+nums[right]:
                    right-=1
                else:
                    out.append([nums[i],nums[left],nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left-1]: #Remove duplicates 
                        left += 1

        return out


