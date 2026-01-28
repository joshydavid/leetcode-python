from collections import deque


class Solution:
    def calculate_indegree_adj_list(self, n, adj_list):
        """
        GIVEN_ADJACENCY_LIST
        adj_list = {
            0: [1],
            1: [2, 3],
            2: [],
            3: [2, 4],
            4: []
        }
        n = 5
        """

        indegrees = [0] * n

        for u in adj_list.keys():
            neighbours = adj_list[u]
            for neighbour in neighbours:
                indegrees[neighbour] += 1

        return indegrees

    def topological_order(self, n, adj_list):
        indegrees = self.calculate_indegree_adj_list(n, adj_list)

        # enqueue nodes with in-degree 0
        queue = deque([u for u in range(n) if indegrees[u] == 0])
        result = []

        while queue:
            node = queue.popleft()
            result.append(node)

            for neighbour in adj_list[node]:
                indegrees[neighbour] -= 1
                if indegrees[neighbour] == 0:
                    queue.append(neighbour)

        return result

        # Time Complexity: O(V + E)
        # Space Complexity: O(V)

    def calculate_indegree_edges(self, n, edges):
        """
        GIVEN_LIST_OF_EDGES
        edges = [
            (0, 1),
            (1, 2),
            (1, 3),
            (3, 2),
            (3, 4)
        ]
        """

        """
        Note that we can output the indegrees as an array because the nodes are numbered from 0 to n - 1. (We can look up the indegree of node i at index i in the array.) If the nodes were numbered differently, we would need a dictionary to map each node to its indegree.
        """

        indegrees = [0] * n
        for _, v in edges:
            indegrees[v] += 1

        return indegrees


if __name__ == "__main__":
    solution = Solution()

    # indegree - adjacency list
    n = 5
    adj_list = {0: [1], 1: [2, 3], 2: [], 3: [2, 4], 4: []}
    result = solution.calculate_indegree_adj_list(n, adj_list)
    assert result == [0, 1, 2, 1, 1]
    print(result)
    print("Test Case Indegree Adjacency List Passed!")
    print()

    # topological order
    result = solution.topological_order(n, adj_list)
    assert result == [0, 1, 3, 2, 4]
    print(result)
    print("Test Case 1 - Topological Order Passed!")
    print()

    # indegree - edges
    n = 5
    edges = [(0, 1), (1, 2), (1, 3), (3, 2), (3, 4)]
    result = solution.calculate_indegree_edges(n, edges)
    assert result == [0, 1, 2, 1, 1]  # node 0 has 1 in-degree, node 4 has 1 in-degree
    print(result)
    print("Test Case Indegree Edges Passed!")
