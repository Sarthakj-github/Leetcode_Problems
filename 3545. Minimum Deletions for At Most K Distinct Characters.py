class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        
        d={}
        for a in s:
            if a not in d:
                d[a]=0
            d[a]+=1

        if len(d)<=k:
            return 0

        L=list(d.items())
        L.sort(key=lambda x:x[1])
        ans=0
        while len(L)>k:
            ans+=L.pop(0)[1]
        return ans
