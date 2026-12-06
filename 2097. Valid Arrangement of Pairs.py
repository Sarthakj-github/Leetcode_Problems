class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        in_degree = defaultdict(int)
        out_degree = defaultdict(int)
        
        for u, v in pairs:
            graph[u].append(v)
            out_degree[u] += 1
            in_degree[v] += 1
            
        start_node = pairs[0][0]
        for node in out_degree:
            if out_degree[node] > in_degree[node]:
                start_node = node
                break
                
        res = []
        
        def dfs(curr):
            while graph[curr]:
                nxt = graph[curr].pop()
                dfs(nxt)
                res.append([curr, nxt])
                
        dfs(start_node)
        
        return res[::-1]
