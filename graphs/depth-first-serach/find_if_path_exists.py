class Solution:
    def validPath(self, n, edges, source, destination):
        """
        {
            0 : [1]
            1 : [0, 2]
            2 : [0, 1]
        }
        """

        if source == destination:
            return True

        graph = {i: [] for i in range(n)}
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        visited = set()

        def dfs(node):
            if node in visited:
                return False

            if node == destination:
                return True

            visited.add(node)

            for neighbour in graph.get(node, []):
                if neighbour in visited:
                    continue

                if dfs(neighbour):
                    return True

            return False

        return dfs(source)

        # Time Complexity: O(V + E)
        # Space Complexity: O(V + E)


if __name__ == "__main__":
    solution = Solution()

    n = 3
    edges = [[0, 1], [1, 2], [2, 0]]
    source = 0
    destination = 2
    result = solution.validPath(n, edges, source, destination)
    assert result == True
    print(result)
    print("Test Case 1 Passed!")
