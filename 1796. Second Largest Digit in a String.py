class Solution:
    def secondHighest(self, s: str) -> int:
        
        a,b=-1,-1
        for i in s:
            if i.isdigit():
                j=int(i)
                if j>a:
                    a,b=j,a
                elif j!=a and j>b:
                    b=j
        return b
