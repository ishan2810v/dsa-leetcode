class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        res=[]
        left=0
        right=len(nums)-1
        while left<=right:
            if nums[left]**2>nums[right]**2:
                res.append(nums[left]**2)
                left+=1
            else:
                res.append(nums[right]**2)
                right-=1
        res.reverse()
        return res