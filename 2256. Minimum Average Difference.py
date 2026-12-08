class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        
        n=len(nums)
        L=[nums[0]]
        for i in range(1,n):
            L.append(nums[i]+L[i-1])
        
        M=[L[-1]]
        for i in range(1,n):
            M.append(M[i-1]-nums[i-1])
            
        for i in range(n):
            L[i]//=(i+1)
            M[i]//=(n-i)
        
        K=[]
        for i in range(n-1):
            K.append(abs(L[i]-M[i+1]))
        
        K.append(L[-1])
        
        m=min(K)
        
        for i in range(n):
            if K[i]==m:
                return i
