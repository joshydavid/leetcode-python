from collections import deque


class Solution:
    def bfs_levels(self, graph, source_node):
        visited = {source_node}
        queue = deque([source_node])
        result = []

        while queue:
            level = []

            for _ in range(len(queue)):
                curr_node = queue.popleft()
                level.append(curr_node)

                # process neighbours
                for neighbour in graph.get(source_node, []):
                    if neighbour in visited:
                        continue

                    queue.append(neighbour)
                    visited.add(neighbour)

                result.append(level)

            return result
