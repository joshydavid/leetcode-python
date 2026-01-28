from collections import defaultdict, deque


class Solution:
    def calculate_indegree(self, adj_list):

        # initialise nodes
        indegrees = defaultdict(int)
        for u in adj_list:
            indegrees[u] = 0
            for neighbour in adj_list[u]:
                indegrees[neighbour] = (
                    0  # ensure that nodes that do not appear in keys, but only as neighbours are still in the graph
                )

        # count in-degrees
        for u in adj_list:
            for neighbour in adj_list[u]:
                indegrees[neighbour] += 1

        return indegrees

    def topo_order(self, adj_list):

        indegrees = self.calculate_indegree(adj_list)

        queue = deque([u for u in indegrees if indegrees[u] == 0])
        result = []

        while queue:
            curr_node = queue.popleft()
            result.append(curr_node)

            for neighbour in adj_list.get(curr_node, []):
                indegrees[neighbour] -= 1
                if indegrees[neighbour] == 0:
                    queue.append(neighbour)

        if len(result) != len(indegrees):
            raise ValueError("Graph contains a cycle")

        return result


if __name__ == "__main__":
    solution = Solution()

    adj_list = {"A": ["B"], "B": ["C", "D"], "D": ["C", "E"]}
    indegree = solution.calculate_indegree(adj_list)
    print(indegree)
    print()

    result = solution.topo_order(adj_list)
    assert any(
        result == order
        for order in [["A", "B", "D", "E", "C"], ["A", "B", "D", "C", "E"]]
    )
    print(result)
    print("Test Case 1 Passed!")
