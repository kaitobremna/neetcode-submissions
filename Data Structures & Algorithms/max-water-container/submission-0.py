class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left=0
        right=len(heights)-1
        max_vol=0

        while left<right:
            vol=(right-left)*min(heights[left],heights[right])
            max_vol=max(max_vol,vol)
            #Whichever height is the smallest is the limiting factor
            if heights[left]<heights[right]: 
                left+=1
            elif heights[left]>heights[right]:
                right-=1
            else:
                #If same height, increment both
                left+=1
                right-=1
        return max_vol