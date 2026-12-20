class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        class UnionSet:
            def __init__(self, n):
                self.parent = [i for i in range(n)]
                self.rank = [1 for _ in range(n)]
            # 1-->2--->3--->4
            # 
            def find(self, x):
                if x != self.parent[x]:
                    self.parent[x] = self.find(self.parent[x])
                return self.parent[x]
            
            def union(self, u, v):
                p1 = self.find(u)
                p2 = self.find(v)
                if p1 == p2:
                    return False
                if self.rank[p1] < self.rank[p2]:
                    self.parent[p1] = p2
                    self.rank[p2] += self.rank[p1]
                else:
                    self.parent[p2] = p1
                    self.rank[p1] += self.rank[p2]
                return True
        US = UnionSet(len(edges))
        for u, v in edges:
            if not US.union(u - 1, v - 1):
                return [u, v]
        
                



