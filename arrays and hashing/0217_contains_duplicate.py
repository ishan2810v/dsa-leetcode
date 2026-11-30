#Problem 217 , contains duplicate
#Pattern Hash Maps 
#Time o(n) Space o(n)


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        dic={}
        for i in nums:
            if i in dic:
                return True
            else:
                dic[i]=1
        return False