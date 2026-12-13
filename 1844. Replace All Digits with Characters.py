class Solution:
    def replaceDigits(self, s: str) -> str:
        ns=''
        n=len(s)
        for i in range(0,n,2):
            ns+=s[i]
            if i!=(n-1):
                ns+=chr(ord(s[i])+int(s[i+1]))
        return ns
