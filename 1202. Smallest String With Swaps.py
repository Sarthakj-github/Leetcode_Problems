class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))
        
        def find(i):
            path = []
            while parent[i] != i:
                path.append(i)
                i = parent[i]
            for node in path:
                parent[node] = i
            return i
        
        def union(i, j):
            root_i = find(i)
            root_j = find(j)
            if root_i != root_j:
                parent[root_i] = root_j

        for a, b in pairs:
            union(a, b)
            
        components = defaultdict(list)
        for i in range(len(s)):
            components[find(i)].append(i)
            
        ans = list(s)
        for indices in components.values():
            chars = sorted([s[i] for i in indices])
            indices.sort()
            for idx, ch in zip(indices, chars):
                ans[idx] = ch
                
        return "".join(ans)
