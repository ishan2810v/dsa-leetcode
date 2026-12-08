class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        left=0
        maxa=0
        basket={}
        for right in range(len(fruits)):
            fruit = fruits[right]
            if fruit in basket:
                basket[fruit] += 1
            else:
                basket[fruit] = 1
            while len(basket) > 2:
                basket[fruits[left]]-=1
                if basket[fruits[left]] == 0:
                    del basket[fruits[left]]
                left+=1
            maxa = max(maxa, right - left + 1)
        return(maxa)