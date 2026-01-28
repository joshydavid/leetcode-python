from collections import deque


class Solution:
    def numBusesToDestination(self, routes, source, target):
        """
        1 : [0]
        2 : [0]
        7 : [0, 1]
        3 : [1]
        6 : [1]

        source = 1, targer = 6
        take the first bus from bus stop 7 then take the second bus to bus stop 6.
        """

        if source == target:
            return 0  # no bus required

        graph = {}
        for bus, route in enumerate(routes):
            for stop in route:
                if stop not in graph:
                    graph[stop] = []

                graph[stop].append(bus)

        queue = deque()  # [(curr_bus, num_buses)]
        visited = set()

        for bus in graph.get(source, []):
            queue.append((bus, 1))
            visited.add(bus)

        while queue:
            curr_bus, num_buses = queue.popleft()
            for stop in routes[curr_bus]:
                if stop == target:
                    return num_buses

                # explore neighbours
                for neighbour in graph.get(stop, []):
                    if neighbour in visited:
                        continue

                    queue.append((neighbour, num_buses + 1))
                    visited.add(neighbour)

        return -1


if __name__ == "__main__":
    solution = Solution()

    routes = [[1, 2, 7], [3, 6, 7]]
    source = 1
    target = 6
    result = solution.numBusesToDestination(routes, source, target)
    assert result == 2
    print(result)
    print("Test Case 1 Passed!")
