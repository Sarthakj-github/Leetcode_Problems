class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        
        n=len(nums)
        ans=0
        for i in range(n-1):
            M,m=nums[i],nums[i]
            for j in range(i+1,n):
                M=max(M,nums[j])
                m=min(m,nums[j])
                ans+=M-m
        
        return ans
