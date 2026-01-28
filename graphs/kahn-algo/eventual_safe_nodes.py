from collections import defaultdict, deque


class Solution:
    def eventualSafeNodes(self, graph):
        """
        - count outgoing edges
        - reverse graph
        """

        n = len(graph)
        outdegrees = [0] * n
        reverse_graph = defaultdict(list)

        for node in range(n):
            outdegrees[node] = len(graph[node])
            for neighbour in graph[node]:
                reverse_graph[neighbour].append(node)

        queue = deque([i for i in range(n) if outdegrees[i] == 0])
        safe_nodes = []

        while queue:
            curr_node = queue.popleft()
            safe_nodes.append(curr_node)

            for neighbour in reverse_graph.get(curr_node, []):
                outdegrees[neighbour] -= 1
                if outdegrees[neighbour] == 0:
                    queue.append(neighbour)

        return sorted(safe_nodes)

        # Time Complexity: O(V + E)
        # Space Complexity: O(V + E)
