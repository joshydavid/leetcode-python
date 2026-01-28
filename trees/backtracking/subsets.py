# Decision tree - choose or don't choose?


class Solution:
    def subsets(self, nums):
        if not nums:
            return [[]]

        result = []

        def backtrack(solution, index):
            if index == len(nums):
                result.append(solution[:])
                return

            # pick - left child
            solution.append(nums[index])
            backtrack(solution, index + 1)
            solution.pop()

            # don't pick - right child
            backtrack(solution, index + 1)

        backtrack([], 0)
        return result


if __name__ == "__main__":
    solution = Solution()

    nums = [1, 2, 3]
    result = solution.subsets(nums)
    assert result == [[1, 2, 3], [1, 2], [1, 3], [1], [2, 3], [2], [3], []]
    print(result)
    print("Test Case 1 Passed!")
