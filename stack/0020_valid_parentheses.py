class Solution:
    def isValid(self, s: str) -> bool:
        stacks=[]
        dic = {")": "(", "]": "[", "}": "{"}
        for i in range (len(s)):
            if s[i]=="(" or s[i]=="[" or s[i]=="{" :
                stacks.append(s[i])
            else:
                if len(stacks)==0:
                    return False
                if stacks[-1]==dic[s[i]]:
                    stacks.pop()
                else:
                    return False
        return len(stacks)==0