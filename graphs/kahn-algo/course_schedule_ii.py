from collections import defaultdict, deque


class Solution:
    def findOrder(self, numCourses: int, prerequisites):
        """
        b -> a
        """
        indegrees = [0] * numCourses
        graph = defaultdict(list)

        # init adjacency list and calculate in-degrees
        for course, prereq in prerequisites:
            graph[prereq].append(course)
            indegrees[course] += 1

        # enque nodes with in-degree 0
        queue = deque([i for i in range(numCourses) if indegrees[i] == 0])
        courses_taken = []

        while queue:
            curr_course = queue.popleft()
            courses_taken.append(curr_course)

            # decrement neighbours
            for neighbour in graph.get(curr_course, []):
                indegrees[neighbour] -= 1
                if indegrees[neighbour] == 0:
                    queue.append(neighbour)

        return courses_taken if len(courses_taken) == numCourses else []

        # Time Complexity: O(V + E)
        # Space Complexity: O(V + E)


if __name__ == "__main__":
    solution = Solution()

    numCourses = 2
    prerequisites = [[1, 0]]
    result = solution.findOrder(numCourses, prerequisites)
    assert result == [0, 1]
    print(result)
    print("Test Case 1 Passed!")
