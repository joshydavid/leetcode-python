import heapq
from collections import defaultdict

class Solution:
    def networkDelayTime(self, times, n, source):
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))

        min_times = {}
        min_heap = [(0, source)] # (time to source, source)

        while min_heap:
            time_needed, node = heapq.heappop(min_heap)
            if node in min_times:
                continue

            min_times[node] = time_needed

            for neighbour_node, neighbour_time in graph.get(node, []):
                if neighbour_node in min_times:
                    continue

                heapq.heappush(min_heap, (neighbour_time + time_needed, neighbour_node))

        return max(min_times.values()) if len(min_times) == n else -1
