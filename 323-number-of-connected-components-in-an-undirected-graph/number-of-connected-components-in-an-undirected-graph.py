class Solution:
    def countComponents(self, n: int, edges: list[list[int]]) -> int:
        adjList = {i : [] for i in range(n)}

        for n1, n2 in edges:
            adjList[n1].append(n2)
            adjList[n2].append(n1)

        visit = set()

        def dfs(current, previous):
            if current in visit:
                return False
            
            visit.add(current)
            
            for j in adjList[current]:
                if j == previous:
                    continue
                if j in visit:
                    continue
                if not dfs(j, current):
                    return False
            return True

        islands = 0
        for i in range(n):
            if i in visit:
                continue
            else:
                dfs(i, i-1)
                islands += 1

        return islands