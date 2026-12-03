class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        
        nodes_links = {i: beforeItems[i] for i in range(n)}
        group_links = {i: set() for i in range(m)}

        for i in range(n):
            for j in beforeItems[i]:
                if group[j] != group[i]:
                    group_links[group[i]].add(group[j])  
        
        def topo_sort(adj):
            res = []
            vis = {}
            for u in adj: vis[u] = 0
            
            def dfs(u):
                if vis[u] == 1: return False
                if vis[u] == 2: return True
                vis[u] = 1
                for v in adj[u]:
                    if not dfs(v): return False
                vis[u] = 2
                res.append(u)
                return True
            
            for u in adj:
                if vis[u] == 0 and not dfs(u): return []
            return res

        item_order = topo_sort(nodes_links)
        group_order = topo_sort(group_links)
        
        if not item_order or not group_order:
            return []
        
        g_rank = {g: i for i, g in enumerate(group_order)}
        i_rank = {x: i for i, x in enumerate(item_order)}
        
        return sorted(range(n), key=lambda x: (g_rank[group[x]], i_rank[x]))
