class Solution:
    def dfs_adj_list(self, n, edges):
        """
        n = 4 where n is the number of nodes in the graph
        edges = [[0, 1], [1, 2], [2, 3], [3, 0], [0, 2]]

        adj_list = {
            0: [1, 3, 2],
            1: [0, 2],
            2: [1, 3, 0],
            3: [2, 0]
        }
        """

        graph = {i: [] for i in range(n)}
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        visited = set()

        def dfs_helper(node):
            if node in visited:
                return

            visited.add(node)

            # explore neighbours
            for neighbour in graph.get(node, []):
                if neighbour in visited:
                    continue

                dfs_helper(neighbour)

        dfs_helper(0)  # start DFS from node 0
        return visited  # or any other processing
