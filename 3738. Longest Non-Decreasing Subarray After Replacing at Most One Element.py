class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        
        n=len(nums)
        if n<3:
            return n
        F=[1]
        B=[1]

        for i in range(1,n):
            if nums[i-1]<=nums[i]:
                F.append(F[-1]+1)
            else:
                F.append(1)

        for i in range(n-2,-1,-1):
            if nums[i]<=nums[i+1]:
                B.append(B[-1]+1)
            else:
                B.append(1)
        
        B=B[::-1]

        ans=min(n,max(F)+1)
        for i in range(1,n-1):
            if nums[i-1]<=nums[i+1]:
                ans=max(ans,F[i-1]+B[i+1]+1)
        
        return ans
