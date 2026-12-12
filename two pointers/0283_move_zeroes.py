class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        slow=0
        for i in range(len(nums)):
            if(nums[i]==0):
                continue
            else:
                nums[i],nums[slow]=nums[slow],nums[i]
                slow+=1