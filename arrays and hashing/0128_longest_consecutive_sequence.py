class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        sets=set(nums)
        longest=0
        for num in sets:
            if num-1 in sets:
                continue 
            else:
                length=1
                while num+length in sets:
                    length+=1
                longest=max(longest,length)
        return longest