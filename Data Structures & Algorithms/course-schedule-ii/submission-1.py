class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj_list = [[] for _ in range(numCourses)]
        indegree = [0 for _ in range(numCourses)]
        for u, v in prerequisites:
            adj_list[v].append(u)
            indegree[u] += 1
        q = collections.deque([])
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
        # [1], []
        #  0, 1
        order = []
        while q:
            c = q.popleft()
            order.append(c)
            for n in adj_list[c]:
                indegree[n] -= 1
                if indegree[n] == 0:
                    q.append(n)
        return order if len(order) == numCourses else []