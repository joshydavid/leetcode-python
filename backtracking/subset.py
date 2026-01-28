class Solution:
    def subsets(self, nums):
        result, solution = [], []

        def backtrack(i):
            if i == len(nums):
                result.append(solution[:])
                return

            # don't pick
            backtrack(i + 1)

            # pick
            solution.append(nums[i])
            backtrack(i + 1)
            solution.pop()

        backtrack(0)
        return result
