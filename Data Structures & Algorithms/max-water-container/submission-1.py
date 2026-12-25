class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left=0
        right=len(heights)-1
        vol=0
        while(left<right):
            vol1= min(heights[left],heights[right])*(right-left)
            vol=max(vol,vol1)
            if(heights[left]<heights[right]):
                left+=1
            else:
                right-=1
        return vol

        