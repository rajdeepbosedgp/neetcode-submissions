class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        f={}
        for i in nums:
            if i in f:
                f[i]+=1
            else:
                f[i]=1
        for j in f:
            if f[j]>1:
                return True
        return False