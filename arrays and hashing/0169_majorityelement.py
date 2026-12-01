class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        set={}
        for num in nums:
            if num in set:
                set[num]+=1
            else:
                set[num]=1
        most=max(set,key=set.get)
        return most