class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count={}
        for i in nums:
            if i not in count:
                count[i]=1
            else:
                count[i]+=1
        sorted_freq = sorted(count.items(), key=lambda x: x[1], reverse=True)
        res = []
        for i in range(k):
            res.append(sorted_freq[i][0])
        return res