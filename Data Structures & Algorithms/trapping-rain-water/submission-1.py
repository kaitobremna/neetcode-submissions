class Solution:
    def trap(self, height: List[int]) -> int:
        left=0
        right=len(height)-1
        suffix=[0]*len(height)
        prefix=[0]*len(height)
        running_total=0
        while left!=len(height):
            if left==0:
                prefix[left]=height[left]
                suffix[right]=height[right]
                left+=1
                right-=1
                continue
            prefix[left]=max(height[left],prefix[left-1])
            suffix[right]=max(height[right],suffix[right+1])
            left+=1
            right-=1

        for i in range(len(height)):
            running_total+=min(prefix[i],suffix[i])-height[i]
        
        return running_total
