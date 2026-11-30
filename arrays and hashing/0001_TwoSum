class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen={}
        for i in range(len(nums)):
            partner=target-nums[i]
            if partner in seen :
                return [seen[partner],i]
            seen[nums[i]]=i
