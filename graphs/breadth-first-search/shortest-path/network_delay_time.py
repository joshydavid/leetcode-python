from collections import defaultdict
import heapq


class Solution:
    def networkDelayTime(self, times, n: int, k: int) -> int:
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u - 1].append((v - 1, w))

        times = [float("inf")] * n
        heap = [(0, k - 1)]  # (weight, node)
        times[k - 1] = 0

        while heap:
            curr_weight, u = heapq.heappop(heap)
            if curr_weight > times[u]:
                continue

            for v, weight in graph.get(u, []):
                if times[u] + weight < times[v]:
                    times[v] = times[u] + weight
                    heapq.heappush(heap, (times[v], v))

        max_times = max(times)
        return max_times if max_times < float("inf") else -1

        # distances[i] holds the shortest distance from source node to node i
        # getting the max distance meant that how long it takes for the signal to propagate
        # if any node was not reached, the max_distance is float("inf")
        # float("inf") == float("inf") will return -1
