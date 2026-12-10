class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        
        n=len(nums)
        d={}
        for i in range(n):
            d[nums[i]]=i
        
        for a,b in operations:
            d[b]=d[a]
            del d[a]
        
        for a in d:
            nums[d[a]]=a
        
        return nums
