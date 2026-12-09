class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        s = sum(nums[:k])
        max_s = s

        for i in range(k, len(nums)):
            s = s - nums[i-k] + nums[i]
            max_s = max(max_s, s)

        return max_s / k