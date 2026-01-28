from collections import defaultdict
import heapq


class Solution:
    def dijkstra_algo(self, num_nodes, source, edges):
        """
        graph {
            node: [(path, weight)]
        }
        """

        graph = defaultdict(list)
        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))

        distances = [float("inf")] * num_nodes
        distances[source] = 0  # starting weight at node 0 is 0

        heap = [(0, source)]  # (weight, node)
        while heap:
            curr_distance, u = heapq.heappop(heap)
            if curr_distance > distances[u]:
                continue

            for v, weight in graph.get(u, []):
                # if there is a path that is shorter than the current best known distance
                # replace it, known as "relaxing an edge"
                if distances[u] + weight < distances[v]:
                    distances[v] = distances[u] + weight
                    heapq.heappush(heap, (distances[v], v))


if __name__ == "__main__":
    solution = Solution()

    num_nodes = 7
    source = 0
    edges = [
        (0, 1, 2),
        (0, 2, 6),
        (1, 3, 5),
        (2, 3, 8),
        (3, 4, 10),
        (3, 5, 15),
        (4, 5, 6),
        (4, 6, 2),
        (5, 6, 6),
    ]

    result = solution.dijkstra_algo(num_nodes, source, edges)
    assert result == [0, 2, 6, 7, 17, 22, 19]
    print(result)
    print("Test Case 1 Passed!")
