class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        f={}
        for i in range(len(nums)):
            d=target-nums[i]
            if d in f:
                return [f[d],i]
            f[nums[i]]=i
        