from collections import deque


class Solution:
    def bfs(self, graph, source_node):
        """
        adj_list = {
            "1": ["2", "4"],
            "2": ["1", "3"],
            "3": ["2", "4"],
            "4": ["1", "3", "5"],
            "5": ["4"]
        }
        """
        queue = deque([source_node])
        visited = {source_node}

        while queue:
            curr_node = queue.popleft()

            # explore neighbours
            for neighbour in graph.get(curr_node, []):
                if neighbour in visited:
                    continue

                queue.append(neighbour)
                visited.add(neighbour)
