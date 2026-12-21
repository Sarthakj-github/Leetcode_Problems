class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1,n2=len(s1),len(s2)

        def get_splits(s):
            m=len(s)
            if m==1:
                return (int(s),)
            if m==2:
                return (int(s),int(s[0])+int(s[1]))
            a,b,c=int(s[0]),int(s[1]),int(s[2])
            return (int(s),a+int(s[1:]),int(s[:2])+c,a+b+c)

        nxt1=[0]*n1
        i=0
        while i<n1:
            if '1'<=s1[i]<='9':
                k=i
                while k<n1 and '1'<=s1[k]<='9':
                    k+=1
                sp=get_splits(s1[i:k])
                while i<k:
                    nxt1[i]=(k,sp)
                    i+=1
            else:
                nxt1[i]=(i+1,None)
                i+=1

        nxt2=[0]*n2
        j=0
        while j<n2:
            if '1'<=s2[j]<='9':
                k=j
                while k<n2 and '1'<=s2[k]<='9':
                    k+=1
                sp=get_splits(s2[j:k])
                while j<k:
                    nxt2[j]=(k,sp)
                    j+=1
            else:
                nxt2[j]=(j+1,None)
                j+=1

        memo={}
        def dfs(i,j,diff):
            if i==n1 and j==n2:
                return diff==0
            key=(i,j,diff)
            res=memo.get(key)
            if res is not None:
                return res
            ans=False
            if i<n1 and nxt1[i][1] is not None and diff<=0:
                k,sp=nxt1[i]
                for v in sp:
                    if dfs(k,j,diff+v):
                        ans=True
                        break
            elif j<n2 and nxt2[j][1] is not None and diff>=0:
                k,sp=nxt2[j]
                for v in sp:
                    if dfs(i,k,diff-v):
                        ans=True
                        break
            elif diff>0:
                if j<n2:
                    if nxt2[j][1] is not None:
                        k,sp=nxt2[j]
                        for v in sp:
                            if dfs(i,k,diff-v):
                                ans=True
                                break
                    else:
                        ans=dfs(i,j+1,diff-1)
            elif diff<0:
                if i<n1:
                    if nxt1[i][1] is not None:
                        k,sp=nxt1[i]
                        for v in sp:
                            if dfs(k,j,diff+v):
                                ans=True
                                break
                    else:
                        ans=dfs(i+1,j,diff+1)
            elif i<n1 and j<n2 and s1[i]==s2[j]:
                ans=dfs(i+1,j+1,0)
            memo[key]=ans
            return ans

        return dfs(0,0,0)
