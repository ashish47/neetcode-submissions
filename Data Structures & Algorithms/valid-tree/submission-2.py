class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        class UnionSet:
            def __init__(self, n):
                self.parent = [i for i in range(n)]
                self.rank = [1 for _ in range(n)]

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
            def maxRank(self):
                return max(self.rank)
        US = UnionSet(n)
        for u, v in edges:
            if not US.union(u, v):
                return False
        return True if n == US.maxRank() else False
        
                



