class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        L=[abs(x) for x in nums]
        L.sort()
        return L[-1]*L[-2]*100000
