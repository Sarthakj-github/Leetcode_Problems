class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        p={i:-1 for i in range(n)}

        def find(x):
            while p[x]!=-1:
                x=p[x]
            
            return x
        
        def union(a,b):
            pa,pb=find(a),find(b)
            
            if pa==pb:
                return True
            elif pa<pb:
                p[pb]=pa
            else:
                p[pa]=pb

            for x,y in restrictions:
                if find(x)==find(y):
                    if pa<pb:
                        p[pb]=-1
                    else:
                        p[pa]=-1
                    return False
            
            return True
        
        res=[]
        for c,d in requests:
            res.append(union(c,d))
        
        return res
