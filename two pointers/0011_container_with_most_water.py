class Solution:
    def maxArea(self, height: list[int]) -> int:
        left=0
        right=len(height)-1
        maxa=0
        while left<right:
            w=right-left
            h=min(height[right],height[left])
            area=w*h
            maxa = max(maxa, area)
            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return maxa