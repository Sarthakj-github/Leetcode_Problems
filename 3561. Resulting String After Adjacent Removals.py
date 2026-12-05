class Solution:
    def resultingString(self, s: str) -> str:
        
        S=[]
        for i in s:
            if S==[]:
                S.append(i)
            elif abs(ord(S[-1])-ord(i)) in (1,25):
                S.pop()
            else:
                S.append(i)
        
        return ''.join(S)
